import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUDIT_SCRIPT = ROOT / "scripts/audit.sh"
AUDIT_SCOPE = ROOT / "docs/audit/audit-scope.json"
AUDIT_FINDINGS = ROOT / "docs/audit/audit-findings.md"


def run_audit(*arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(AUDIT_SCRIPT), *arguments],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )


def test_audit_is_reproducible() -> None:
    first_paths = run_audit("--list-scope").stdout
    second_paths = run_audit("--list-scope").stdout
    first_metrics = json.loads(run_audit("--metrics").stdout)
    second_metrics = json.loads(run_audit("--metrics").stdout)

    assert first_paths == second_paths
    assert first_metrics == second_metrics
    assert all(
        not any(excluded in path.split("/") for excluded in ("node_modules", "dist", "build"))
        for path in first_paths.splitlines()
    )


def test_audit_closure_inventory_covers_every_original_category() -> None:
    findings = AUDIT_FINDINGS.read_text(encoding="utf-8")
    categories = re.findall(
        r"^\|\s*([^|]+?)\s*\|\s*`([^`]+)`",
        findings,
        flags=re.MULTILINE,
    )
    allowed = {
        "confirmed-resolved",
        "confirmed-deferred-with-owner",
        "noise",
        "tool-error",
    }

    assert categories
    assert all(classification in allowed for classification, _category in categories)
    assert len({category for _classification, category in categories}) == len(categories)
    assert {
        "0-topology",
        "1-python",
        "2-react-typescript-javascript",
        "3-css",
        "4-duplication-git-signals",
    }.issubset({category for _classification, category in categories})


def test_standard_gate_commands_are_documented() -> None:
    readme = (ROOT / "docs/audit/README.md").read_text(encoding="utf-8")

    assert "scripts/gate.sh" in readme
    assert "test-audit-is-reproducible" in readme
    assert "test-audit-closure-inventory" in readme
    assert "test-standard-gates-remain-green" in readme
    assert AUDIT_SCOPE.exists()
