import json
import os
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
AUDIT_SCRIPT = REPO_ROOT / "scripts" / "audit.sh"
SCOPE_FILE = REPO_ROOT / "docs" / "audit" / "audit-scope.json"
FINDINGS_FILE = REPO_ROOT / "docs" / "audit" / "audit-findings.md"


def run_audit(*args: str, root: Path | None = None) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    if root is not None:
        env["AUDIT_ROOT"] = str(root)
    return subprocess.run(
        ["bash", str(AUDIT_SCRIPT), *args],
        cwd=REPO_ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )


def test_audit_scope_excludes_generated_trees(tmp_path: Path) -> None:
    included = [
        tmp_path / "app" / "main.py",
        tmp_path / "frontend" / "src" / "App.tsx",
        tmp_path / "frontend" / "src" / "styles" / "base.css",
    ]
    excluded = [
        tmp_path / "venv-dnd-server" / "app" / "copied.py",
        tmp_path / ".venv" / "lib" / "copied.py",
        tmp_path / "mutants" / "app" / "copied.py",
        tmp_path / "node_modules" / "package" / "index.js",
        tmp_path / "app" / "__pycache__" / "cached.py",
        tmp_path / "frontend" / "dist" / "bundle.js",
        tmp_path / "frontend" / "build" / "bundle.js",
        tmp_path / "output" / "copied.css",
        tmp_path / "codebase_audit_report.md",
        tmp_path / "audit-report.txt",
    ]
    for path in [*included, *excluded]:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("owned\n" if path in included else "copied\n", encoding="utf-8")

    result = run_audit("--list-scope", root=tmp_path)

    assert result.returncode == 0, result.stderr
    paths = set(result.stdout.splitlines())
    assert paths == {"app/main.py", "frontend/src/App.tsx", "frontend/src/styles/base.css"}


@pytest.mark.parametrize(
    ("output", "status"),
    [
        ("configuration error", "2"),
        ("Scanned 0 modules", "0"),
        ("broken pipe", "141"),
    ],
)
def test_audit_tools_fail_on_invalid_invocation(output: str, status: str) -> None:
    result = run_audit(
        "--check-analyzer",
        "fixture-analyzer",
        "1",
        "--",
        "sh",
        "-c",
        f"printf '%s\\n' '{output}'; exit {status}",
    )

    assert result.returncode != 0
    assert "TOOL-ERROR" in result.stdout
    assert "fixture-analyzer" in result.stdout


def test_audit_tools_require_owned_inputs() -> None:
    result = run_audit(
        "--check-analyzer",
        "empty-analyzer",
        "0",
        "--",
        "sh",
        "-c",
        "echo should-not-run",
    )

    assert result.returncode != 0
    assert "TOOL-ERROR" in result.stdout
    assert "scanned 0 owned inputs" in result.stdout


def test_audit_inventory_classification() -> None:
    scope = json.loads(SCOPE_FILE.read_text(encoding="utf-8"))
    report = FINDINGS_FILE.read_text(encoding="utf-8")

    assert set(scope) >= {"includes", "excludes", "analyzers", "baseline"}
    assert scope["baseline"]["total_files"] > 0
    assert scope["baseline"]["owned_roots"]
    for classification in ("confirmed", "noise", "tool-error"):
        assert f"| {classification} |" in report
    assert "| evidence | owner path | remediation priority |" in report
    assert "app/" in report
    assert "frontend/src/" in report
