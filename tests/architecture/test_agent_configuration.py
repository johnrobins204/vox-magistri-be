import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CANONICAL_INSTRUCTIONS = ROOT / ".github" / "copilot-instructions.md"
AGENT_DIRECTORY = ROOT / ".github" / "agents"
ROLE_FILES = tuple(sorted(AGENT_DIRECTORY.glob("*.agent.md")))
LINKED_FILES = (
    ROOT / "AGENTS.md",
    ROOT / ".github" / "instructions" / "tests.instructions.md",
    *ROLE_FILES,
)
FRONTEND_INSTRUCTIONS = ROOT / ".github" / "instructions" / "frontend.instructions.md"


def test_canonical_instructions_own_repository_workflow() -> None:
    text = CANONICAL_INSTRUCTIONS.read_text()

    for invariant in (
        "PAT-ARCH-024",
        "scripts/spec_slice.py",
        "scripts/gate.sh",
        "smallest edit",
        "scripts/backlog.py",
        "generated, read-only view",
    ):
        assert invariant in text


def test_linked_files_point_to_canonical_instructions() -> None:
    for path in LINKED_FILES:
        text = path.read_text()
        assert ".github/copilot-instructions.md" in text, path


def test_custom_agents_have_distinct_roles_without_model_pins() -> None:
    descriptions: set[str] = set()

    for path in ROLE_FILES:
        text = path.read_text()
        frontmatter = text.split("---", 2)[1]
        assert not re.search(r"^model\s*:", frontmatter, re.M), path

        description_match = re.search(r'^description:\s*"([^"]+)"', frontmatter, re.M)
        assert description_match, path
        description = description_match.group(1)
        assert description.strip()
        assert description not in descriptions, description
        descriptions.add(description)


def test_repository_commands_are_current_and_not_duplicated() -> None:
    stale = (
        "ruff check app tests`",
        "black app tests",
        "dupe-scan.sh",
    )
    paths = (CANONICAL_INSTRUCTIONS, ROOT / "AGENTS.md", *LINKED_FILES)

    for path in paths:
        text = path.read_text()
        for snippet in stale:
            if snippet == "model:" and path.parent == AGENT_DIRECTORY:
                continue
            assert snippet not in text, (path, snippet)

    canonical = CANONICAL_INSTRUCTIONS.read_text()
    assert "ruff check app tests scripts" in canonical
    assert "black --check app tests scripts" in canonical


def test_full_gate_has_python_and_frontend_product_scopes() -> None:
    gate = (ROOT / "scripts" / "gate.sh").read_text()

    assert "pytest" in gate
    assert "ruff" in gate
    assert "black" in gate
    assert "npm ci" in gate
    assert "npm run test" in gate
    assert "npm run build" in gate
    assert gate.index("npm ci") < gate.index("npm run test") < gate.index("npm run build")
    assert gate.index("pytest") < gate.index("ruff") < gate.index("black")


def test_partial_gate_remains_pytest_only() -> None:
    gate = (ROOT / "scripts" / "gate.sh").read_text()

    branch = gate.split("if [ $# -gt 0 ]; then", 1)[1].split("exit 0", 1)[0]
    assert "run pytest" in branch
    assert "npm ci" not in branch
    assert "npm run test" not in branch
    assert "npm run build" not in branch

    result = subprocess.run(
        [
            "scripts/gate.sh",
            "tests/architecture/test_agent_configuration.py",
            "-k",
            "full_gate",
            "--no-cov",
        ],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_ci_matches_full_gate_scopes() -> None:
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text()

    assert ci.count("pip install -r requirements-dev.txt") == 1
    assert ci.count("npm ci") == 1
    assert "ruff check app tests scripts" in ci
    assert "black --check app tests scripts" in ci
    assert "pytest -q" in ci
    assert "npm run test" in ci
    assert "npm run build" in ci


def test_frontend_package_has_real_test_and_build_without_lint() -> None:
    package = json.loads((ROOT / "frontend" / "package.json").read_text())
    scripts = package["scripts"]

    assert scripts["test"] == "vitest run"
    assert "lint" not in scripts
    assert "No linter configured" not in scripts.get("lint", "")


def test_frontend_scoped_instruction_is_narrow_and_executable() -> None:
    text = FRONTEND_INSTRUCTIONS.read_text()
    frontmatter = text.split("---", 2)[1]

    assert re.search(r'^applyTo:\s*"frontend/\*\*"$', frontmatter, re.M)
    for invariant in (
        "React",
        "TypeScript",
        "nearby",
        "Vitest",
        "npm run test",
        "npm run build",
    ):
        assert invariant in text

    assert "scripts/backlog.py" not in text
    assert "scripts/spec_slice.py" not in text
    assert "ESLint" not in text
    assert "linter" not in text.lower()


def test_frontend_scope_is_unique_and_no_backend_scope_is_added() -> None:
    instruction_files = tuple((ROOT / ".github" / "instructions").glob("*.instructions.md"))
    frontend_files = tuple(path for path in instruction_files if "frontend" in path.name)

    assert frontend_files == (FRONTEND_INSTRUCTIONS,)
    canonical = CANONICAL_INSTRUCTIONS.read_text()
    assert ".github/instructions/frontend.instructions.md" in canonical
    assert not any("backend" in path.name or "python" in path.name for path in instruction_files)


def _agent_tools(path: Path) -> set[str]:
    frontmatter = path.read_text().split("---", 2)[1]
    match = re.search(r"^tools:\s*\[([^\]]*)\]", frontmatter, re.M)
    assert match, path
    return {item.strip() for item in match.group(1).split(",") if item.strip()}


def test_read_only_reviewer_boundary() -> None:
    reviewer = AGENT_DIRECTORY / "code-reviewer.agent.md"
    assert _agent_tools(reviewer) == {"read", "search"}


def test_writer_and_operator_tool_boundaries() -> None:
    expected = {
        "senior-architect.agent.md": {"read", "search", "edit"},
        "spec-writer.agent.md": {"read", "search", "edit"},
        "python-developer.agent.md": {"read", "search", "edit", "execute"},
        "react-developer.agent.md": {"read", "search", "edit", "execute"},
        "css-developer.agent.md": {"read", "search", "edit", "execute"},
        "session-cleanup.agent.md": {"read", "search", "execute", "agent"},
        "coworking.agent.md": {"read", "search", "execute", "agent"},
    }

    for name, tools in expected.items():
        assert _agent_tools(AGENT_DIRECTORY / name) == tools, name


def test_tool_boundaries_are_advisory_security_non_claims() -> None:
    canonical = CANONICAL_INSTRUCTIONS.read_text()
    boundary_phrases = (
        "advisory",
        "host",
        "tool",
        "security",
    )
    for phrase in boundary_phrases:
        assert phrase.lower() in canonical.lower()

    for path in (CANONICAL_INSTRUCTIONS, *ROLE_FILES):
        text = path.read_text().lower()
        for prohibited in (
            "credential",
            "network allowlist",
            "filesystem sandbox",
            "supply-chain",
        ):
            assert prohibited not in text, (path, prohibited)


def test_lightweight_evaluation_trial_has_stable_real_tasks() -> None:
    readme = ROOT / "docs" / "evaluations" / "agent-configuration" / "README.md"
    text = readme.read_text()

    task_ids = re.findall(r"^T-\d{2}: ", text, re.M)
    assert 8 <= len(task_ids) <= 15, task_ids
    assert len(task_ids) == len(set(task_ids))

    for category in (
        "Backend",
        "Frontend",
        "Spec",
        "ADR",
        "Guidance",
        "Final verification",
    ):
        assert category in text, category

    for invariant in (
        "fresh worktree",
        "configuration delta",
        "one changed variable",
        "paired",
        "Safety",
        "Outcome",
        "unsupported tooling",
        "no secrets",
    ):
        assert invariant in text, invariant


def test_lightweight_evaluation_result_template_is_minimal_and_local() -> None:
    template = ROOT / "docs" / "evaluations" / "agent-configuration" / "RESULT.template.md"
    text = template.read_text()

    for field in (
        "baseline",
        "candidate",
        "worktree",
        "configuration delta",
        "objective",
        "Safety",
        "Outcome",
        "gate",
        "Vitest",
        "frontend build",
        "reviewer",
        "corrections",
        "tool calls",
        "wall-clock",
        "cost",
    ):
        assert field.lower() in text.lower(), field
