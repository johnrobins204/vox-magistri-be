"""SPEC-0084 governance checks for the dedicated frontend compendium."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs" / "specs" / "SPEC-0084-dedicated-frontend-compendium.md"
ADR = ROOT / "docs" / "adr" / "0065-dedicated-frontend-compendium-composition.md"
HOST_ADR = ROOT / "docs" / "adr" / "0066-compendium-application-menu-modal.md"
PATTERN = (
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
    match = re.search(
        r"^## 3\. Work Packages\n(?P<body>.*?)(?=^## 4\.)",
        source,
        re.MULTILINE | re.DOTALL,
    )
    assert match is not None, "SPEC-0084 has no work-package section"
    package_matches = list(
        re.finditer(
            r"^### WP-(?P<number>\d+): (?P<title>[^\n]+)\n(?P<body>.*?)(?=^### WP-|\Z)",
            match.group("body"),
            re.MULTILINE | re.DOTALL,
        )
    )
    return [
        (int(item.group("number")), item.group("title"), item.group("body"))
        for item in package_matches
    ]


def test_req95_gate_01_coupled_acceptance_links_and_final_evidence():
    spec_source = _text(SPEC)
    adr_source = _text(ADR)
    host_adr_source = _text(HOST_ADR)
    pattern_source = _text(PATTERN)
    index_source = _text(PATTERN_INDEX)

    adr_front = _front_matter(ADR)
    host_adr_front = _front_matter(HOST_ADR)
    assert adr_front["status"] == "superseded"
    assert adr_front["superseded_by"] == "ADR-0066"
    assert host_adr_front["status"] == "accepted"
    assert host_adr_front["supersedes"] == "ADR-0065"
    assert _front_matter(PATTERN)["status"] == "accepted"
    index_row = next(
        (line for line in index_source.splitlines() if line.startswith("| PAT-ARCH-032 ")),
        "",
    )
    assert re.search(r"^\| PAT-ARCH-032 \|[^|]+\|[^|]+\| accepted \|", index_row)
    host_adr_normalized = " ".join(host_adr_source.split())
    pattern_normalized = " ".join(pattern_source.split())
    assert (
        "explicitly accepted this ADR and the PAT-ARCH-032 host-placement "
        "correction together as the sole acceptance gate for REQ-0096"
    ) in host_adr_normalized
    assert (
        "human explicitly accepted the host-placement correction in "
        "PAT-ARCH-032 and ADR-0066 together as the sole acceptance gate for "
        "REQ-0096"
    ) in pattern_normalized
    assert "ADR-0066" in index_row and "REQ-0096" in index_row
    assert "application shell composes a feature-owned modal" in pattern_normalized

    for source in (adr_source, pattern_source, spec_source):
        assert "2026-12-17" in source
        assert "ADR-0065" in source
        assert "PAT-ARCH-032" in source
        assert re.search(r"accept(?:ed|ance).{0,120}together", source, re.DOTALL | re.I)
    assert "PAT-ARCH-032" in adr_source and "SPEC-0084" in adr_source
    assert "ADR-0065" in pattern_source and "SPEC-0084" in pattern_source
    assert "ADR-0065" in index_row
    assert "SPEC-0084" in index_row
    assert "REQ-0095" in index_row
    assert "sole" in spec_source.casefold() and "single" in adr_source.casefold()
    assert "implementation remains pending" in adr_source

    assert (
        "## Verification evidence" in spec_source
    ), "WP-4 final evidence is still pending: no Verification evidence section"
    evidence_source = spec_source.split("## Verification evidence", 1)[1]
    for package in ("WP-1", "WP-2", "WP-3", "WP-4"):
        assert package in evidence_source
    for recorded in ("red", "green", "scripts/gate.sh", "npm run test", "npm run build"):
        assert recorded in evidence_source.casefold()


def test_req95_gov_01_four_test_first_one_writer_frontend_only_packages():
    spec_source = _text(SPEC)
    packages = _work_packages(spec_source)

    assert [(number, title) for number, title, _ in packages] == [
        (1, "Add coupled frontend-compendium governance checks"),
        (2, "Build the barrel-composed React compendium and integration"),
        (3, "Add the module-owned compendium visual treatment"),
        (4, "Record the combined decision, evidence and frontend-only handoff"),
    ]
    assert [
        re.search(r"^- \*\*Code-writer:\*\* (.+)$", body, re.MULTILINE).group(1)
        for _, _, body in packages
    ] == [
        "Python Developer",
        "React Developer",
        "CSS Developer",
        "Python Developer (workflow/docs route)",
    ]
    assert all(
        len(re.findall(r"^- \*\*Code-writer:\*\*", body, re.MULTILINE)) == 1
        for _, _, body in packages
    )

    for number, _, body in packages:
        assert re.search(
            r"test-first|before product work|First add|first; expected red|/02 first",
            body,
            re.IGNORECASE | re.DOTALL,
        ), f"WP-{number} does not retain test-first ordering"
        files_match = re.search(
            r"^- \*\*Files:\*\* (?P<files>.*?)(?=^- \*\*Inputs:\*\*)",
            body,
            re.MULTILINE | re.DOTALL,
        )
        assert files_match is not None, f"WP-{number} has no bounded file list"
        paths = re.findall(r"`([^`]+)`", files_match.group("files"))
        assert paths, f"WP-{number} has no explicit file paths"
        assert all(
            path.startswith(("tests/", "frontend/", "docs/")) for path in paths
        ), f"WP-{number} includes a non-frontend governance path: {paths}"

    assert re.search(
        r"Ordering is WP-1 governance tests, WP-2 React behavior/structure, "
        r"WP-3 CSS,\s+then WP-4 evidence/handoff record",
        spec_source,
    )
    assert "No package may edit `app/`" in spec_source


def test_req95_gov_02_backend_gaps_are_separate_and_not_backend_work_packages():
    spec_source = _text(SPEC)
    discovery = re.search(
        r"\*\*Backend gaps \(not planned\):\*\* (?P<text>[^\n]+)",
        spec_source,
    )
    adaptation = re.search(
        r"\*\*Backend gap \(not planned\):\*\* (?P<text>[^\n]+)",
        spec_source,
    )
    assert discovery is not None
    assert adaptation is not None
    assert "catalog-discovery endpoint" in discovery.group("text")
    assert "server-side catalog search" in discovery.group("text")
    assert "frontend model/client" not in discovery.group("text")
    assert "/api/v1/reference/backgrounds" in adaptation.group("text")
    assert "frontend model/client is absent" in adaptation.group("text")
    assert "catalog-discovery endpoint" not in adaptation.group("text")

    packages = _work_packages(spec_source)
    assert len(packages) == 4
    for number, _, body in packages:
        files_match = re.search(
            r"^- \*\*Files:\*\* (?P<files>.*?)(?=^- \*\*Inputs:\*\*)",
            body,
            re.MULTILINE | re.DOTALL,
        )
        assert files_match is not None
        assert not re.search(
            r"`(?:app|server|backend)/[^`]+`",
            files_match.group("files"),
            re.IGNORECASE,
        ), f"WP-{number} owns backend implementation files"
    assert not re.search(
        r"^### WP-\d+:.*(?:backend|service|route|model)",
        spec_source,
        re.IGNORECASE | re.MULTILINE,
    )


def test_req95_doc_01_exact_combined_acceptance_remains_the_only_gate():
    spec_source = _text(SPEC)
    adr_source = _text(ADR)
    host_adr_source = _text(HOST_ADR)
    pattern_source = _text(PATTERN)
    index_source = _text(PATTERN_INDEX)
    spec_normalized = " ".join(spec_source.split())
    adr_normalized = " ".join(adr_source.split())
    pattern_normalized = " ".join(pattern_source.split())

    adr_front = _front_matter(ADR)
    host_adr_front = _front_matter(HOST_ADR)
    assert adr_front["status"] == "superseded"
    assert adr_front["superseded_by"] == "ADR-0066"
    assert host_adr_front["status"] == "accepted"
    assert host_adr_front["supersedes"] == "ADR-0065"
    assert _front_matter(PATTERN)["status"] == "accepted"
    index_row = next(
        (line for line in index_source.splitlines() if line.startswith("| PAT-ARCH-032 ")),
        "",
    )
    assert re.search(r"^\| PAT-ARCH-032 \|[^|]+\|[^|]+\| accepted \|", index_row)
    for identifier in ("ADR-0065", "PAT-ARCH-032", "SPEC-0084", "REQ-0095"):
        assert identifier in index_row
    assert "accepted" in " ".join(host_adr_source.splitlines()).casefold()
    assert "sole acceptance gate for REQ-0096" in " ".join(host_adr_source.split())

    assert (
        "Acceptance record (2026-12-17): the human explicitly accepted this ADR "
        "and PAT-ARCH-032 together as the sole frontend-only approval gate for "
        "REQ-0095. No second acceptance gate is required."
    ) in adr_normalized
    assert (
        "Acceptance record (2026-12-17): the human explicitly accepted "
        "PAT-ARCH-032 and ADR-0065 together as the single frontend-only approval "
        "gate for REQ-0095. No second gate is required."
    ) in pattern_normalized
    assert (
        "**Acceptance record (2026-12-17):** the human explicitly accepted ADR-0065 "
        "and PAT-ARCH-032 together as the sole frontend-only approval gate."
    ) in spec_normalized
    assert "do not request or create another" in spec_source
    assert "SPEC-0084" in adr_source and "PAT-ARCH-032" in adr_source
    assert "SPEC-0084" in pattern_source and "ADR-0065" in pattern_source


def test_req95_doc_02_verification_records_evidence_ownership_and_handoff():
    spec_source = _text(SPEC)
    evidence_source = " ".join(spec_source.split("## Verification evidence", 1)[1].split())
    req95_test_ids = re.findall(
        r"^def (test_req95_[a-z0-9_]+)\(\):",
        _text(Path(__file__)),
        re.MULTILINE,
    )

    assert req95_test_ids == [
        "test_req95_gate_01_coupled_acceptance_links_and_final_evidence",
        "test_req95_gov_01_four_test_first_one_writer_frontend_only_packages",
        "test_req95_gov_02_backend_gaps_are_separate_and_not_backend_work_packages",
        "test_req95_doc_01_exact_combined_acceptance_remains_the_only_gate",
        "test_req95_doc_02_verification_records_evidence_ownership_and_handoff",
    ]

    expected_evidence = {
        "WP-1 — Python Developer / governance": (
            "1 expected failure",
            "2 passed",
            "Ruff and Black passed",
        ),
        "WP-2 — React Developer / behavior and structure": (
            "Vitest red run",
            "41 focused tests passed",
            "204 full frontend tests passed",
            "npm run build",
        ),
        "WP-3 — CSS Developer / visual treatment": (
            "4 expected CSS failures",
            "3 compendium CSS tests passed",
            "5 style-audit tests passed",
            "208 full frontend tests passed",
        ),
        "WP-4 — Python Developer (workflow/docs route)": (
            "was red",
            "passed **5 tests",
            "scripts/quick-regression.sh",
        ),
    }
    for heading, outcomes in expected_evidence.items():
        package_evidence = re.search(
            rf"{re.escape(heading)}(?P<body>.*?)(?=\s-\s\*\*WP-\d|\Z)",
            evidence_source,
        )
        assert package_evidence is not None
        for outcome in outcomes:
            assert outcome in package_evidence.group(
                "body"
            ), f"{heading} omits actual evidence: {outcome}"

    for command in (
        "focused Vitest",
        "npm run test",
        "npm run build",
        "scripts/gate.sh",
        "Ruff and Black",
    ):
        assert command in evidence_source
    assert (
        "WP-1 governance → WP-2 barrel-composed behavior/structure → WP-3 "
        "module-owned CSS → WP-4 accepted-decision/evidence record"
    ) in evidence_source
    assert "primitives -> semantics -> components -> modules" in spec_source

    assert "**Backend gaps (not planned):** no catalog-discovery endpoint" in evidence_source
    assert "no server-side catalog search" in evidence_source
    assert "no backend implementation package is implied" in evidence_source
    assert "/api/v1/reference/backgrounds" in evidence_source
    assert "frontend model/client is now completed frontend-only" in evidence_source
    assert "all compendium behavior" in evidence_source
    assert "typed backgrounds adaptation and CSS are frontend-owned" in evidence_source

    packages = _work_packages(spec_source)
    assert len(packages) == 4
    for _, _, body in packages:
        files_match = re.search(
            r"^- \*\*Files:\*\* (?P<files>.*?)(?=^- \*\*Inputs:\*\*)",
            body,
            re.MULTILINE | re.DOTALL,
        )
        assert files_match is not None
        assert not re.search(
            r"`(?:app|server|backend)/[^`]+`",
            files_match.group("files"),
            re.IGNORECASE,
        )
