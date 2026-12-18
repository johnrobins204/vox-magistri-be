"""SPEC-0086 governance checks for the compendium navigator."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "docs" / "specs" / "SPEC-0086-compendium-grouped-navigator.md"
ADR_0066 = ROOT / "docs" / "adr" / "0066-compendium-application-menu-modal.md"
ADR_0067 = ROOT / "docs" / "adr" / "0067-compendium-grouped-navigator-detail-frame.md"
PATTERN_031 = ROOT / "docs" / "patterns" / "architecture" / "PAT-ARCH-031-layered-css-ownership.md"
PATTERN_032 = (
    ROOT
    / "docs"
    / "patterns"
    / "architecture"
    / "PAT-ARCH-032-dedicated-frontend-feature-barrel-composition.md"
)
PATTERN_INDEX = ROOT / "docs" / "patterns" / "INDEX.md"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _front_matter(path: Path) -> dict[str, str]:
    source = _text(path)
    match = re.match(r"^---\n(?P<front>.*?)\n---\n", source, re.DOTALL)
    assert match is not None, f"{path.relative_to(ROOT)} has no front matter"
    return dict(line.split(": ", 1) for line in match.group("front").splitlines() if ": " in line)


def _work_packages(source: str) -> list[tuple[int, str, str]]:
    section = re.search(
        r"^## 3\. Work Packages\n(?P<body>.*?)(?=^## 4\.)",
        source,
        re.MULTILINE | re.DOTALL,
    )
    assert section is not None, "SPEC-0086 has no work-package section"
    matches = re.finditer(
        r"^### WP-(?P<number>\d+): (?P<title>[^\n]+)\n" r"(?P<body>.*?)(?=^### WP-|\Z)",
        section.group("body"),
        re.MULTILINE | re.DOTALL,
    )
    return [
        (int(match.group("number")), match.group("title"), match.group("body")) for match in matches
    ]


def _files_body(body: str, number: int) -> str:
    match = re.search(
        r"^- \*\*Files(?::\*\*|\*\*(?: \([^)]+\))?:) " r"(?P<files>.*?)(?=^- \*\*Inputs:\*\*)",
        body,
        re.MULTILINE | re.DOTALL,
    )
    assert match is not None, f"WP-{number} has no bounded Files list"
    return match.group("files")


def test_req97_gate_01_accepted_single_gate_and_neighbours() -> None:
    adr_front = _front_matter(ADR_0067)
    adr_source = _text(ADR_0067)
    index_source = _text(PATTERN_INDEX)

    assert adr_front["status"] == "accepted"
    assert adr_front["requirement"] == "REQ-0097"
    assert re.search(
        r"Acceptance record \(2026-12-17\):.*?single architecture gate for "
        r"REQ-0097.*?No additional gate is required\.",
        " ".join(adr_source.split()),
    )
    assert _front_matter(ADR_0066)["status"] == "accepted"
    assert _front_matter(PATTERN_032)["status"] == "accepted"
    assert "PAT-ARCH-033" not in index_source
    assert not list((ROOT / "docs" / "patterns").glob("**/PAT-ARCH-033*.md"))


def test_req97_gov_01_five_test_first_single_gate_packages() -> None:
    source = _text(SPEC)
    packages = _work_packages(source)

    assert [(number, title) for number, title, _ in packages] == [
        (1, "Add governance tests for the single gate, scope and evidence"),
        (2, "Add the pure grouping and summary model"),
        (3, "Build the navigator, detail frame and pane behavior"),
        (4, "Style the navigator, detail frame and responsive panes"),
        (5, "Record evidence and verify canonical status"),
    ]
    assert [
        re.search(r"^- \*\*Code-writer:\*\* (.+)$", body, re.MULTILINE).group(1)
        for _, _, body in packages
    ] == [
        "Python Developer (governance/lint route)",
        "React Developer",
        "React Developer",
        "CSS Developer",
        (
            "Documentation/Tooling Writer (workflow/docs route; documentation-only, "
            "not the Python Developer)"
        ),
    ]
    for number, _, body in packages:
        assert len(re.findall(r"^- \*\*Code-writer:\*\*", body, re.MULTILINE)) == 1
        assert re.search(r"\bG1\b", body), f"WP-{number} does not retain Gate G1"
        assert re.search(
            r"test|retain the red|record evidence only after|expect only GOV-04 red",
            body,
            re.IGNORECASE | re.DOTALL,
        ), f"WP-{number} is not test-first"
    assert not re.search(r"\bG(?:2|3|4|5)\b", source)
    assert re.search(r"no additional gate", source, re.IGNORECASE)


def test_req97_gov_02_packages_preserve_frontend_docs_only_scope() -> None:
    source = _text(SPEC)
    packages = _work_packages(source)
    assert len(packages) == 5

    files_by_package: dict[int, list[str]] = {}
    for number, _, body in packages:
        files = re.findall(r"`([^`]+)`", _files_body(body, number))
        assert files, f"WP-{number} has no explicit paths"
        assert not any(re.match(r"(?:app|backend|server)/", path) for path in files)
        files_by_package[number] = files

    for number in (1, 2, 3):
        assert not any(path.endswith(".css") for path in files_by_package[number])
    assert all(
        not path.endswith((".ts", ".tsx")) or path.endswith(".test.ts")
        for path in files_by_package[4]
    )
    assert re.search(r"\*\*Non-goals:\*\*[^\n]*\bbackend\b", source)
    assert re.search(r"frontend and docs only", source)


def test_req97_gov_03_pattern_031_index_matches_accepted_file_without_semantics() -> None:
    pattern_status = _front_matter(PATTERN_031)["status"]
    index_row = next(
        (line for line in _text(PATTERN_INDEX).splitlines() if line.startswith("| PAT-ARCH-031 ")),
        "",
    )
    assert pattern_status == "accepted"
    assert re.search(
        rf"^\| PAT-ARCH-031 \|[^|]+\|[^|]+\| {re.escape(pattern_status)} \|",
        index_row,
    )
    normalized_adr = " ".join(_text(ADR_0067).split())
    normalized_spec = " ".join(_text(SPEC).split())
    assert "No pattern is created, changed or superseded." in normalized_adr
    assert "without semantic change" in normalized_spec


def test_req97_gov_04_final_spec_records_all_package_and_manual_evidence() -> None:
    source = _text(SPEC)
    match = re.search(
        r"^## Verification evidence\s*$\n(?P<body>.*)\Z",
        source,
        re.MULTILINE | re.DOTALL,
    )
    assert match is not None, "WP-5 evidence is pending: no Verification evidence section"
    evidence = match.group("body")
    for package in ("WP-1", "WP-2", "WP-3", "WP-4", "WP-5"):
        assert package in evidence
    assert re.search(r"\bred\b", evidence, re.IGNORECASE)
    assert re.search(r"\bgreen\b", evidence, re.IGNORECASE)
    for manual_check in ("M1", "M2", "M3", "M4", "M5"):
        assert manual_check in evidence
