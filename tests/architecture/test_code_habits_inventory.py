"""WP-0 evidence checks for SPEC-0049 / REQ-0062."""

from __future__ import annotations

import ast
import json
import shutil
import subprocess
import tomllib
import warnings
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "app"
REVIEW = ROOT / "docs" / "reviews" / "REQ-0062-code-habits-baseline.md"
RUFF = ROOT / "venv-dnd-server" / "bin" / "ruff"
INVENTORY_ROOTS = (APP,)
INVENTORY_BUDGETS = {
    "getattr calls": 114,
    "broad handlers": 64,
    "Any arguments": 335,
    "callable(getattr(...)) probes": 0,
    "BLE001 inline suppressions": 14,
}
APPROVED_BLE001_NOQA_FILES = {
    "app/services/recap_retrieval.py",
    "app/api/v1/session.py",
    "app/api/v1/turn.py",
    "app/intelligence/query_expansion.py",
    "app/intelligence/tools/rules.py",
    "app/intelligence/workflows/executor.py",
    "app/metadata.py",
    "app/services/inference_prompt_builder.py",
    "app/services/inference_service.py",
    "app/services/tool_sdk_adapters.py",
    "app/services/tool_service.py",
    "app/services/turn/turn_draft_service.py",
    "tests/repos/test_sqlite_store.py",
    "tests/tools/test_slash_dispatch.py",
}


def _python_files() -> list[Path]:
    return sorted(path for root in INVENTORY_ROOTS for path in root.rglob("*.py"))


def _is_broad_exception(handler: ast.ExceptHandler) -> bool:
    if handler.type is None:
        return True
    types = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
    return any(
        isinstance(node, ast.Name) and node.id in {"Exception", "BaseException"} for node in types
    )


def _ruff(*arguments: str) -> tuple[int, str, str]:
    executable = RUFF if RUFF.exists() else Path(shutil.which("ruff") or "")
    assert executable.exists()
    completed = subprocess.run(
        [str(executable), *arguments],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    return completed.returncode, completed.stdout, completed.stderr


def _ruff_diagnostics(*arguments: str) -> list[dict[str, object]]:
    returncode, stdout, stderr = _ruff(
        "check",
        "--no-cache",
        "--output-format",
        "json",
        *arguments,
        "app",
        "tests",
        "scripts",
    )
    assert returncode in {0, 1}, stderr
    return json.loads(stdout)


def test_ruff_configuration_and_command_scope():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["tool"]["ruff"]["target-version"] == "py313"
    assert config["tool"]["ruff"]["lint"]["select"] == [
        "E",
        "F",
        "I",
        "UP",
        "B",
        "SIM",
        "BLE001",
        "S110",
        "S112",
    ]
    assert config["tool"]["ruff"]["lint"]["ignore"] == ["E501", "B008"]

    gate = (ROOT / "scripts" / "gate.sh").read_text(encoding="utf-8")
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "check app tests scripts" in gate
    assert "run: ruff check app tests scripts" in ci
    assert "--check app tests scripts" in gate
    assert "black --check app tests scripts" in ci


def test_current_ruff_policy_has_machine_readable_zero_baseline():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["tool"]["ruff"]["lint"]["select"] == [
        "E",
        "F",
        "I",
        "UP",
        "B",
        "SIM",
        "BLE001",
        "S110",
        "S112",
    ]
    assert config["tool"]["ruff"]["lint"]["ignore"] == ["E501", "B008"]
    assert _ruff_diagnostics() == []


@pytest.mark.parametrize(
    ("code", "count", "file_count", "fixable_count", "fix"),
    [
        ("BLE001", 0, 0, 0, "Fix is not available."),
        ("S110", 0, 0, 0, "Fix is not available."),
        ("S112", 0, 0, 0, "Fix is not available."),
        ("ANN401", 161, 37, 0, "Fix is not available."),
        ("B009", 0, 0, 0, "Fix is always available."),
        ("B010", 0, 0, 0, "Fix is always available."),
    ],
)
def test_candidate_rule_measured_in_isolation(
    code: str,
    count: int,
    file_count: int,
    fixable_count: int,
    fix: str,
):
    returncode, stdout, stderr = _ruff("rule", code, "--output-format", "json")
    assert returncode == 0, stderr
    metadata = json.loads(stdout)
    assert metadata["code"] == code
    assert metadata["preview"] is False
    assert metadata["fix"] == fix

    diagnostics = _ruff_diagnostics("--isolated", "--select", code)
    assert len(diagnostics) == count
    assert len({diagnostic["filename"] for diagnostic in diagnostics}) == file_count
    assert sum(diagnostic["fix"] is not None for diagnostic in diagnostics) == fixable_count


def test_candidate_rules_are_not_enabled_or_suppressed_without_approval():
    lint = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["ruff"][
        "lint"
    ]
    assert lint["select"] == [
        "E",
        "F",
        "I",
        "UP",
        "B",
        "SIM",
        "BLE001",
        "S110",
        "S112",
    ]
    assert lint["ignore"] == ["E501", "B008"]
    per_file_ignores = lint.get("per-file-ignores", {})
    assert {path: codes for path, codes in per_file_ignores.items() if "BLE001" in codes} == {}
    assert per_file_ignores == {}
    noqa_files = {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / "app").rglob("*.py")
        if "noqa: BLE001" in path.read_text(encoding="utf-8")
    } | {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / "tests").rglob("*.py")
        if path != Path(__file__)
        if "noqa: BLE001" in path.read_text(encoding="utf-8")
    }
    assert noqa_files == APPROVED_BLE001_NOQA_FILES
    assert len(noqa_files) <= INVENTORY_BUDGETS["BLE001 inline suppressions"]
    instructions = (ROOT / ".github" / "copilot-instructions.md").read_text(encoding="utf-8")
    for rule in (
        "Do not add compatibility aliases",
        "Type collaborators with a small Protocol",
        "Give collaborators one constructor shape",
        "Do not silently swallow exceptions",
        "Keep one failure contract per operation",
    ):
        assert rule in instructions
    assert "check app tests scripts" in (ROOT / "scripts" / "gate.sh").read_text(encoding="utf-8")
    assert "run: ruff check app tests scripts" in (
        ROOT / ".github" / "workflows" / "ci.yml"
    ).read_text(encoding="utf-8")


def test_named_hotspots_and_extracted_surfaces():
    mutations = ast.parse((APP / "services" / "character_mutations.py").read_text())
    game_mutation = ast.parse((APP / "services" / "game_mutation_service.py").read_text())
    assignments = {
        node.target.id: ast.unparse(node.value)
        for tree in (mutations, game_mutation)
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.value is not None
    }
    assert "MUTATOR_REGISTRY" in assignments
    assert "TYPE_REGISTRY" in assignments
    assert any(
        isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "TypedMutator" for target in node.targets
        )
        for node in game_mutation.body
    )


def test_t04_consultant_candidate_counts():
    getattr_calls: list[ast.Call] = []
    broad_handlers: list[tuple[str, int, ast.ExceptHandler]] = []
    callable_getattr_calls: list[tuple[str, int]] = []
    silent_swallow_locations: list[tuple[str, int]] = []
    any_arguments: list[tuple[str, str, str]] = []

    for path in _python_files():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        relative = path.relative_to(ROOT).as_posix()
        parents = {
            child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)
        }
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "getattr"
            ):
                getattr_calls.append(node)
                parent = parents.get(node)
                if (
                    isinstance(parent, ast.Call)
                    and isinstance(parent.func, ast.Name)
                    and parent.func.id == "callable"
                ):
                    callable_getattr_calls.append((relative, node.lineno))
            elif isinstance(node, ast.ExceptHandler) and _is_broad_exception(node):
                broad_handlers.append((relative, node.lineno, node))
                if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                    silent_swallow_locations.append((relative, node.lineno))
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
                arguments = [
                    *node.args.posonlyargs,
                    *node.args.args,
                    *node.args.kwonlyargs,
                    *([node.args.vararg] if node.args.vararg else []),
                    *([node.args.kwarg] if node.args.kwarg else []),
                ]
                for argument in arguments:
                    if argument.annotation and any(
                        isinstance(child, ast.Name) and child.id == "Any"
                        for child in ast.walk(argument.annotation)
                    ):
                        any_arguments.append((relative, node.name, argument.arg))

    measurements = {
        "getattr calls": len(getattr_calls),
        "broad handlers": len(broad_handlers),
        "Any arguments": len(any_arguments),
        "callable(getattr(...)) probes": len(callable_getattr_calls),
    }
    for label, actual in measurements.items():
        budget = INVENTORY_BUDGETS[label]
        assert actual <= budget, (
            f"{label} rose to {actual} (budget {budget}); "
            "fix the regression rather than raising the budget."
        )
        if actual < budget:
            warnings.warn(
                f"{label} fell to {actual} (budget {budget}); lower INVENTORY_BUDGETS.",
                stacklevel=2,
            )
    assert silent_swallow_locations == []
    collaborator_arguments = {
        ("app/services/turn/turn_draft_service.py", "__init__", "store"),
        ("app/services/turn/turn_draft_service.py", "__init__", "preview_collaborator"),
        ("app/services/turn/turn_draft_service.py", "__init__", "tool_service"),
        ("app/services/turn/turn_draft_service.py", "preview", "collaborator"),
        ("app/services/turn/turn_workflow_service.py", "__init__", "rng"),
    }
    assert collaborator_arguments.isdisjoint(any_arguments)
    assert len(collaborator_arguments) == 5


def test_alias_candidates_are_not_registries_or_typing_assignments():
    character_mutations = ast.parse(
        (APP / "services" / "character_mutations.py").read_text(encoding="utf-8")
    )
    actual_aliases = {
        target.id: ast.unparse(node.value)
        for node in character_mutations.body
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    assert actual_aliases == {}

    aliases = {
        (path.relative_to(ROOT).as_posix(), target.id, node.value.id)
        for path in _python_files()
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    assert {
        alias
        for alias in aliases
        if alias[1]
        in {
            "add_condition_mutator",
            "damage_mutator",
            "heal_mutator",
            "level_up_mutator",
            "remove_condition_mutator",
            "temp_hp_mutator",
            "prepare_whole_plan",
            "execute_workflow",
            "commit_turn",
        }
    } == set()

    economy = ast.parse(
        (APP / "services" / "action_economy" / "action_economy_service.py").read_text(
            encoding="utf-8"
        )
    )
    assert not any(
        isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "prepare_whole_plan"
            for target in node.targets
        )
        for node in ast.walk(economy)
    )
    build_services = (APP / "services" / "build_services.py").read_text(encoding="utf-8")
    assert '"turn_draft": draft_service' in build_services
    assert "turn.draft_service =" not in build_services
    assert "turn.draft =" not in build_services
    assert "turn.turn_draft =" not in build_services
    game_mutation = (APP / "services" / "game_mutation_service.py").read_text(encoding="utf-8")
    assert "TypedMutator =" in game_mutation
    assert "TYPE_REGISTRY: " in game_mutation


def test_review_snapshots_ownership_and_stop_conditions():
    review = REVIEW.read_text(encoding="utf-8")
    for path in (
        ".github/BACKLOG.json",
        "docs/patterns/spec/cleanup-regression-linters.md",
        "docs/requirements/LOG.md",
        "docs/adr/0041-reconciled-code-habits-remediation.md",
        "docs/specs/SPEC-0049-reconciled-code-habits-remediation.md",
    ):
        assert path in review
    assert "Staged: none" in review
    assert "STOP" in review
    assert "2026-12-09T21:58:24-05:00" in review
