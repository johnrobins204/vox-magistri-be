#!/usr/bin/env python3
"""Deterministic codebase audit runner."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import UTC, datetime
from fnmatch import fnmatch
from pathlib import Path

from audit_arch import check_py_arch
from audit_configs import BIOME_CONFIG, DEPCRUISER_CONFIG, STYLELINT_CONFIG

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
AUDIT_ROOT = Path(os.environ.get("AUDIT_ROOT", ROOT_DIR)).resolve()
SCOPE_FILE = Path(os.environ.get("AUDIT_SCOPE_FILE", ROOT_DIR / "docs/audit/audit-scope.json"))
REPORT_FILE = Path(os.environ.get("AUDIT_REPORT_FILE", AUDIT_ROOT / "codebase_audit_report.md"))

VULTURE_FINDINGS_EXIT = 3
STYLELINT_FINDINGS_EXIT = 2
SIGNAL_EXIT_FLOOR = 126
CHECK_ANALYZER_MIN_ARGS = 4
TOP_LARGEST_COUNT = 15

ERROR_RE = re.compile(
    r"configuration(error|.*(error|failed))|failed to parse|not a valid configuration|"
    r"0 modules|Checked 0 files|No files matching|no files found|no input files|"
    r"broken pipe|ENOENT|no such file or directory|cannot find module",
    re.IGNORECASE,
)

def _is_excluded(rel: str, dir_excludes: list[str], file_excludes: list[str]) -> bool:
    parts = rel.split("/")[:-1]
    for pat in dir_excludes:
        if any(part == pat or (pat.endswith("*") and fnmatch(part, pat)) for part in parts):
            return True
    return any(fnmatch(rel, pat) for pat in file_excludes)


def collect_scope() -> list[str]:
    scope = json.loads(SCOPE_FILE.read_text(encoding="utf-8"))
    exts = tuple(scope["extensions"])
    dir_ex = scope["excludes"]["directories"]
    file_ex = scope["excludes"]["files"]
    found: list[str] = []
    for inc in scope["includes"]:
        base = AUDIT_ROOT / inc
        if not base.exists():
            continue
        for p in base.rglob("*") if base.is_dir() else [base]:
            if p.is_file() and p.name.endswith(exts):
                rel = p.relative_to(AUDIT_ROOT).as_posix()
                if not _is_excluded(rel, dir_ex, file_ex):
                    found.append(rel)
    return sorted(found)


def _count_lines(rel: str) -> int:
    with (AUDIT_ROOT / rel).open(encoding="utf-8", errors="ignore") as fh:
        return sum(1 for _ in fh)


def scope_metrics() -> dict:
    scope = json.loads(SCOPE_FILE.read_text(encoding="utf-8"))
    paths = collect_scope()
    by_ext: dict[str, int] = defaultdict(int)
    lines: dict[str, int] = defaultdict(int)
    for rel in paths:
        ext = Path(rel).suffix
        by_ext[ext] += 1
        lines[ext] += _count_lines(rel)
    return {
        "total_files": len(paths),
        "total_lines": sum(lines.values()),
        "files_by_extension": dict(by_ext),
        "lines_by_extension": dict(lines),
        "owned_roots": scope["includes"],
    }


def _is_expected_exit(label: str, code: int) -> bool:
    if code in (0, 1):
        return True
    if label.startswith("Vulture dead code"):
        return code == VULTURE_FINDINGS_EXIT
    if label == "Stylelint stylesheet diagnostics":
        return code == STYLELINT_FINDINGS_EXIT
    if label == "Dependency-cruiser frontend graph":
        return 0 < code < SIGNAL_EXIT_FLOOR
    return False


def check_analyzer(
    label: str,
    input_count_str: str,
    cmd: list[str],
    cwd: Path | None = None,
    env: dict[str, str] | None = None,
) -> tuple[bool, str]:
    if not input_count_str.isdigit() or int(input_count_str) == 0:
        return False, f"TOOL-ERROR: {label} scanned 0 owned inputs; refusing to interpret its output."

    proc = subprocess.run(
        cmd, cwd=cwd or AUDIT_ROOT, env=env, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    if not _is_expected_exit(label, proc.returncode):
        return False, f"TOOL-ERROR: {label} exited with unexpected status{proc.returncode}.\n{proc.stdout}"
    if ERROR_RE.search(proc.stdout):
        return False, f"TOOL-ERROR: {label} did not perform a valid scan.\n{proc.stdout}"
    return True, proc.stdout


def _parse_wallace_json(raw: str) -> dict[str, int]:
    d = json.loads(raw)
    return {
        "rules": d["rules"]["total"],
        "selectors": d["selectors"]["total"],
        "declarations": d["declarations"]["total"],
        "important": d["declarations"]["importants"]["total"],
        "id_selectors": d["selectors"]["id"]["total"],
        "empty_rules": d["rules"]["empty"]["total"],
        "media_queries": d["atrules"]["media"]["total"],
        "bytes": d["stylesheet"]["size"],
    }


def audit_css_wallace(rel_css: list[str]) -> tuple[bool, str]:
    totals: dict[str, int] = dict.fromkeys(
        ("rules", "selectors", "declarations", "important", "id_selectors", "empty_rules", "media_queries", "bytes"),
        0,
    )
    analyzed = 0
    errors: list[str] = []
    for rel in rel_css:
        proc = subprocess.run(
            ["npx", "--yes", "wallace-cli@3.0.0", rel, "--json"],
            cwd=AUDIT_ROOT, stdin=subprocess.DEVNULL, text=True, capture_output=True, check=False,
        )
        if proc.returncode != 0:
            errors.append(rel)
            continue
        try:
            row = _parse_wallace_json(proc.stdout)
        except (ValueError, KeyError) as exc:
            errors.append(f"{rel}: {exc}")
            continue
        analyzed += 1
        for key, val in row.items():
            totals[key] += val

    pct = (analyzed / len(rel_css) * 100) if rel_css else 0.0
    lines = [
        "CSS ANALYZER COVERAGE",
        f"Expected files: {len(rel_css)}",
        f"Analyzed files: {analyzed}",
        f"Failed files: {len(errors)}",
        f"Coverage: {pct:.1f}%",
        "",
        "AGGREGATE CSS METRICS",
        *[f"{k}: {v}" for k, v in totals.items()],
    ]
    if errors:
        lines.extend(["", "ANALYSIS FAILURES", *errors])
    return not errors and bool(rel_css), "\n".join(lines)


def archive_report() -> None:
    if not REPORT_FILE.exists():
        return
    archive_dir = REPORT_FILE.parent / "audit_archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    dest = archive_dir / f"{REPORT_FILE.stem}_{ts}{REPORT_FILE.suffix}"
    n = 1
    while dest.exists():
        dest = archive_dir / f"{REPORT_FILE.stem}_{ts}_{n}{REPORT_FILE.suffix}"
        n += 1
    shutil.move(str(REPORT_FILE), str(dest))
    print(f"Previous report archived: {dest}")


def _resolve_tool(name: str) -> str:
    pyvenv = Path(os.environ.get("AUDIT_VENV", ROOT_DIR / "venv-dnd-server"))
    candidate = pyvenv / "bin" / name
    return str(candidate) if candidate.is_file() else (shutil.which(name) or name)


def _format_header(owned: list[str]) -> str:
    by_ext_f: dict[str, int] = defaultdict(int)
    by_ext_l: dict[str, int] = defaultdict(int)
    sizes: list[tuple[int, str]] = []
    for rel in owned:
        ext = Path(rel).suffix or "<none>"
        cnt = _count_lines(rel)
        by_ext_f[ext] += 1
        by_ext_l[ext] += cnt
        sizes.append((cnt, rel))
    sizes.sort(reverse=True)
    ext_rows = "\n".join(f"| `{e}` | {by_ext_f[e]} | {by_ext_l[e]:,} |" for e in sorted(by_ext_f))
    top_rows = "\n".join(f"| {c:,} | `{r}` |" for c, r in sizes[:TOP_LARGEST_COUNT])
    return (
        f"# Deterministic Codebase Audit Report\n"
        f"- **Generated:** {datetime.now(UTC).strftime('%Y-%m-%d %H:%M:%S UTC')}\n"
        f"- **Root:** {AUDIT_ROOT.name}\n"
        f"- **Owned files:** {len(owned)}\n"
        f"- **Scope contract:** docs/audit/audit-scope.json\n\n"
        f"Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.\n\n"
        f"## Scope inventory & largest files\n\n"
        f"| Extension | Files | Lines |\n| :--- | ---: | ---: |\n"
        f"{ext_rows}\n| **Total** | **{len(owned)}** | **{sum(by_ext_l.values()):,}** |\n\n"
        f"### Top {TOP_LARGEST_COUNT} largest owned files\n\n| Lines | File |\n| ---: | :--- |\n{top_rows}"
    )


def _format_section(label: str, ok: bool, body: str) -> str:
    cls = "analyzer-complete" if ok else "tool-error"
    return f"\n## {label}\n\n```text\n{body.rstrip()}\nClassification: {cls}\n```"


def _partition_owned(owned: list[str]) -> tuple[list[str], list[str], list[str], list[str]]:
    py_app, py_test, js_files, css_rel = [], [], [], []
    for rel in owned:
        full = str(AUDIT_ROOT / rel)
        if rel.endswith(".py"):
            is_test = rel.startswith("tests/") or "/tests/" in rel or Path(rel).name.startswith("test_") or Path(rel).name == "conftest.py"
            (py_test if is_test else py_app).append(full)
        elif rel.endswith((".js", ".jsx", ".ts", ".tsx")):
            js_files.append(full)
        elif rel.endswith((".css", ".scss")):
            css_rel.append(rel)
    return py_app, py_test, js_files, css_rel


def _run_python_checks(py_app: list[str], py_test: list[str]) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []
    ruff_bin = _resolve_tool("ruff")
    if py_app:
        radon_bin = _resolve_tool("radon")
        vulture_bin = _resolve_tool("vulture")
        cmds = [
            ("Ruff structural diagnostics (app)", [ruff_bin, "check", *py_app, "--select", "C901,PLR,B,F401,F841", "--output-format", "concise"]),
            ("Radon cyclomatic complexity (app)", [radon_bin, "cc", *py_app, "-s", "-a", "-n", "C"]),
            ("Radon maintainability index (app)", [radon_bin, "mi", *py_app, "-s", "-n", "B"]),
            ("Vulture dead code (app)", [vulture_bin, *py_app, "--min-confidence", "80", "--ignore-names", "traceback,exc_type,exc_val,exc_tb,kw,kwargs,args,low,high,collaborator,_*"]),
        ]
        results.extend((lbl, *check_analyzer(lbl, str(len(py_app)), cmd)) for lbl, cmd in cmds)
        results.append(("Python architecture boundaries (app)", *check_py_arch(py_app, AUDIT_ROOT)))

    if py_test:
        cmd = [ruff_bin, "check", *py_test, "--select", "B,F401,F841,PT", "--output-format", "concise"]
        results.append(("Ruff test hygiene", *check_analyzer("Ruff test hygiene", str(len(py_test)), cmd)))

    if py_app:
        cov = Path(os.environ.get("AUDIT_COVERAGE_FILE", AUDIT_ROOT / "coverage.json"))
        mut = Path(os.environ.get("AUDIT_MUTMUT_FILE", AUDIT_ROOT / "mutmut.txt"))
        stats = Path(os.environ.get("AUDIT_MUTMUT_STATS", AUDIT_ROOT / "mutmut-stats.json"))
        if not mut.is_file():
            results.append(("Python test protection evidence", False, f"TOOL-ERROR: Missing mutation evidence: {mut}\nRun: mutmut run && mutmut results > mutmut.txt"))
        else:
            env = {**os.environ, "AUDIT_ROOT": str(AUDIT_ROOT), "AUDIT_COVERAGE_FILE": str(cov), "AUDIT_MUTMUT_FILE": str(mut), "AUDIT_MUTMUT_STATS": str(stats)}
            cmd = [sys.executable, str(SCRIPT_DIR / "audit_test_evidence.py"), *py_app]
            results.append(("Python test protection evidence", *check_analyzer("Python test protection evidence", str(len(py_app)), cmd, env=env)))
    return results


def _run_frontend_checks(js_files: list[str], css_rel: list[str], tmp_path: Path) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []
    fe_dir = AUDIT_ROOT / "frontend"
    if js_files:
        (tmp_path / "biome.json").write_text(json.dumps(BIOME_CONFIG, indent=2), encoding="utf-8")
        (tmp_path / "dependency-cruiser.cjs").write_text(DEPCRUISER_CONFIG, encoding="utf-8")
        cmds = [
            ("Biome frontend diagnostics", ["npx", "--yes", "@biomejs/biome@1.9.4", "lint", f"--config-path={tmp_path}", "--max-diagnostics=500", *js_files]),
            ("Dependency-cruiser frontend graph", ["npx", "--yes", "dependency-cruiser@16.10.0", *js_files, "--config", str(tmp_path / "dependency-cruiser.cjs"), "--ts-config", "tsconfig.app.json", "--output-type", "err-long"]),
        ]
        results.extend((lbl, *check_analyzer(lbl, str(len(js_files)), cmd, cwd=fe_dir)) for lbl, cmd in cmds)

    if css_rel:
        results.append(("Wallace stylesheet metrics", *audit_css_wallace(css_rel)))
        (tmp_path / "stylelint.config.cjs").write_text(STYLELINT_CONFIG, encoding="utf-8")
        css_abs = [str(AUDIT_ROOT / p) for p in css_rel]
        cmd = ["npx", "--yes", "stylelint@16.20.0", *css_abs, "--config", str(tmp_path / "stylelint.config.cjs")]
        results.append(("Stylelint stylesheet diagnostics", *check_analyzer("Stylelint stylesheet diagnostics", str(len(css_abs)), cmd, cwd=fe_dir)))
    return results


def run_audit() -> int:
    owned = collect_scope()
    if not owned:
        print("TOOL-ERROR: scope collector found 0 owned inputs.")
        return 2

    archive_report()
    py_app, py_test, js_files, css_rel = _partition_owned(owned)
    checks = _run_python_checks(py_app, py_test)
    with tempfile.TemporaryDirectory() as tmp:
        checks.extend(_run_frontend_checks(js_files, css_rel, Path(tmp)))

    jscpd_cmd = ["npx", "--yes", "jscpd@4.0.5", *owned, "--min-lines", "10", "--min-tokens", "50", "--reporters", "console"]
    checks.append(("JSCPD duplication", *check_analyzer("JSCPD duplication", str(len(owned)), jscpd_cmd)))

    sections = [_format_header(owned), *(_format_section(lbl, ok, body) for lbl, ok, body in checks)]
    REPORT_FILE.write_text("\n".join(sections) + "\n", encoding="utf-8")

    errors = sum(1 for _, ok, _ in checks if not ok)
    if errors:
        print(f"AUDIT FAILED: {errors} analyzer sections are tool-error; see {REPORT_FILE}.", file=sys.stderr)
        return 2
    print(f"Audit complete: {REPORT_FILE}")
    return 0


def main(argv: list[str]) -> int:
    if not argv:
        return run_audit()
    if argv[0] == "--list-scope":
        for p in collect_scope():
            print(p)
        return 0
    if argv[0] == "--metrics":
        print(json.dumps(scope_metrics(), indent=2, sort_keys=True))
        return 0
    if argv[0] == "--check-analyzer" and len(argv) >= CHECK_ANALYZER_MIN_ARGS:
        cmd = argv[CHECK_ANALYZER_MIN_ARGS:] if argv[3] == "--" else argv[3:]
        ok, out = check_analyzer(argv[1], argv[2], cmd)
        print(out, end="" if out.endswith("\n") else "\n")
        return 0 if ok else 2
    print("usage: audit.sh [--list-scope | --metrics | --check-analyzer LABEL COUNT -- COMMAND ...]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
