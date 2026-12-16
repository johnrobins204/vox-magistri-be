#!/usr/bin/env python3

import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(os.environ["AUDIT_ROOT"]).resolve()

COVERAGE = Path(os.environ["AUDIT_COVERAGE_FILE"])
MUTMUT = Path(os.environ["AUDIT_MUTMUT_FILE"])
STATS = Path(os.environ["AUDIT_MUTMUT_STATS"])

OWNED = {Path(p).resolve().relative_to(ROOT).as_posix() for p in sys.argv[1:]}

STATUSES = {
    "killed",
    "survived",
    "no tests",
    "timeout",
    "suspicious",
    "skipped",
    "caught by type check",
}

MUTANT_RE = re.compile(
    r"^\s*(?P<name>[\w.]+__mutmut_\d+): "
    r"(?P<status>.+?)\s*$"
)


def reject(message):
    print(f"TOOL-ERROR: {message}")
    sys.exit(2)


def load_json(path):
    if not path.is_file():
        reject(f"Missing evidence: {path}")

    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        reject(f"Invalid evidence {path}: {exc}")


def module_to_path(module):
    return module.replace(".", "/") + ".py"


def canonical_path(path):
    candidate = Path(path)

    if candidate.is_absolute():
        try:
            return candidate.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            return None

    return candidate.as_posix().removeprefix("./")


def parse_mutant_name(name):
    base = re.sub(r"__mutmut_\d+$", "", name)

    parts = base.split(".")

    # Find the longest prefix matching an owned Python file.
    for end in range(len(parts), 0, -1):
        module = ".".join(parts[:end])
        path = module_to_path(module)

        if path in OWNED:
            function = ".".join(parts[end:])
            return path, function or "<module>"

    return None


def parse_mutations():
    if not MUTMUT.is_file():
        reject(f"Missing mutation evidence: {MUTMUT}")

    by_file = defaultdict(Counter)
    by_function = defaultdict(Counter)
    unknown = Counter()
    total_recognized = 0

    for line in MUTMUT.read_text(
        encoding="utf-8",
        errors="replace",
    ).splitlines():
        match = MUTANT_RE.match(line)

        if not match:
            continue

        status = match["status"]

        if status not in STATUSES:
            unknown[status] += 1
            continue

        total_recognized += 1
        resolved = parse_mutant_name(match["name"])

        if resolved is None:
            unknown["outside owned scope"] += 1
            continue

        path, function = resolved

        by_file[path][status] += 1
        by_function[(path, function)][status] += 1

    if total_recognized == 0:
        reject("Mutation report contains no recognized results")

    return by_file, by_function, unknown


def parse_coverage():
    data = load_json(COVERAGE)

    if not isinstance(data, dict):
        reject("Coverage report must be a JSON object")

    if not isinstance(data.get("files"), dict):
        reject("Coverage report has no files mapping")

    result = {}

    for filename, entry in data["files"].items():
        path = canonical_path(filename)

        if path not in OWNED:
            continue

        summary = entry.get("summary", {})

        if not isinstance(summary, dict):
            reject(f"Invalid coverage summary for {path}")

        required = ("num_statements", "covered_lines")

        if any(key not in summary for key in required):
            reject(f"Incomplete coverage summary for {path}")

        result[path] = summary

    return result, data.get("meta", {})


def parse_test_associations():
    data = load_json(STATS)

    mapping = data.get("tests_by_mangled_function_name")

    if not isinstance(mapping, dict):
        reject("Mutation statistics have no test association mapping")

    associations = {}

    for name, tests in mapping.items():
        if not isinstance(tests, list):
            reject(f"Invalid test association for {name}")

        resolved = parse_mutant_name(name)

        # Stats keys omit the numbered mutant suffix.
        if resolved is None:
            parts = name.split(".")

            for end in range(len(parts), 0, -1):
                path = module_to_path(".".join(parts[:end]))

                if path in OWNED:
                    resolved = (
                        path,
                        ".".join(parts[end:]) or "<module>",
                    )
                    break

        if resolved is not None:
            associations[resolved] = len(set(tests))

    return associations


def percentage(numerator, denominator):
    if denominator == 0:
        return "N/A"

    return f"{numerator / denominator * 100:.1f}%"


def main():
    coverage, metadata = parse_coverage()

    by_file, by_function, unknown = parse_mutations()

    associations = parse_test_associations()

    print("EVIDENCE INVENTORY")
    print(f"Owned Python files: {len(OWNED)}")
    print(f"Files with coverage evidence: {len(coverage)}")
    print(f"Files with mutation results: {len(by_file)}")
    print(f"Functions with test associations: {len(associations)}")
    print(f"Branch measurement enabled: {metadata.get('branch_coverage', False)}")
    print()

    statements = sum(s["num_statements"] for s in coverage.values())

    covered = sum(s["covered_lines"] for s in coverage.values())

    print("PYTHON STATEMENT COVERAGE")
    print(f"Measured statements: {statements}")
    print(f"Covered statements: {covered}")
    print(f"Statement coverage: {percentage(covered, statements)}")

    if metadata.get("branch_coverage"):
        branches = sum(s.get("num_branches", 0) for s in coverage.values())
        covered_branches = sum(s.get("covered_branches", 0) for s in coverage.values())
        print(f"Branch coverage: {percentage(covered_branches, branches)}")

    print()
    print("MUTATION EFFECTIVENESS")

    totals = Counter()

    for counts in by_file.values():
        totals.update(counts)

    for status in sorted(STATUSES):
        print(f"{status}: {totals[status]}")

    decisive = totals["killed"] + totals["survived"]

    print("Decisive mutation kill rate: " + percentage(totals["killed"], decisive))

    print()
    print("MUTATION HOTSPOTS BY FILE")

    ranking = sorted(
        by_file.items(),
        key=lambda item: (
            item[1]["survived"] + item[1]["no tests"],
            item[1]["survived"],
        ),
        reverse=True,
    )

    for path, counts in ranking[:20]:
        cov = coverage.get(path)

        cov_text = f"{cov.get('percent_covered', 0):.1f}%" if cov is not None else "UNMEASURED"

        print(
            f"{path} | coverage={cov_text} | "
            f"survived={counts['survived']} | "
            f"no_tests={counts['no tests']} | "
            f"killed={counts['killed']}"
        )

    print()
    print("FUNCTION-LEVEL TEST PROTECTION HOTSPOTS")

    function_ranking = sorted(
        by_function.items(),
        key=lambda item: (
            item[1]["survived"] + item[1]["no tests"],
            item[1]["survived"],
        ),
        reverse=True,
    )

    for (path, function), counts in function_ranking[:30]:
        tests = associations.get((path, function))

        test_text = str(tests) if tests is not None else "NO ASSOCIATION RECORDED"

        print(
            f"{path}::{function} | "
            f"survived={counts['survived']} | "
            f"no_tests={counts['no tests']} | "
            f"associated_tests={test_text}"
        )

    if unknown:
        print()
        print("UNCLASSIFIED MUTATION EVIDENCE")

        for reason, count in sorted(unknown.items()):
            print(f"{reason}: {count}")


if __name__ == "__main__":
    main()
