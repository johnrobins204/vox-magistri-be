"""WP-0 evidence checks for SPEC-0049 / REQ-0062."""

from __future__ import annotations

import ast
import json
import shutil
import subprocess
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
REVIEW = ROOT / "docs" / "reviews" / "REQ-0062-code-habits-baseline.md"
RUFF = ROOT / "venv-dnd-server" / "bin" / "ruff"
INVENTORY_ROOTS = (
    APP / "services",
    APP / "intelligence",
    APP / "schemas",
    APP / "models",
)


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


def test_t01_ruff_configuration_and_command_scope():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["tool"]["ruff"]["target-version"] == "py313"
    assert config["tool"]["ruff"]["lint"]["select"] == ["E", "F", "I", "UP", "B", "S112"]
    assert config["tool"]["ruff"]["lint"]["ignore"] == ["E501", "B008"]

    gate = (ROOT / "scripts" / "gate.sh").read_text(encoding="utf-8")
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "check app tests scripts" in gate
    assert "run: ruff check app tests scripts" in ci
    assert "--check app tests scripts" in gate
    assert "black --check app tests scripts" in ci


def test_t11_current_ruff_policy_has_machine_readable_zero_baseline():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["tool"]["ruff"]["lint"]["select"] == ["E", "F", "I", "UP", "B", "S112"]
    assert config["tool"]["ruff"]["lint"]["ignore"] == ["E501", "B008"]
    assert _ruff_diagnostics() == []


@pytest.mark.parametrize(
    ("code", "count", "file_count", "fixable_count", "fix"),
    [
        ("BLE001", 39, 18, 0, "Fix is not available."),
        ("S110", 6, 3, 0, "Fix is not available."),
        ("S112", 0, 0, 0, "Fix is not available."),
        ("ANN401", 164, 26, 0, "Fix is not available."),
        ("B009", 0, 0, 0, "Fix is always available."),
        ("B010", 0, 0, 0, "Fix is always available."),
    ],
)
def test_t12_candidate_rule_measured_in_isolation(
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


def test_t13_candidate_rules_are_not_enabled_or_suppressed_without_approval():
    lint = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["ruff"][
        "lint"
    ]
    assert lint == {
        "select": ["E", "F", "I", "UP", "B", "S112"],
        "ignore": ["E501", "B008"],
    }
    assert "check app tests scripts" in (ROOT / "scripts" / "gate.sh").read_text(encoding="utf-8")
    assert "run: ruff check app tests scripts" in (
        ROOT / ".github" / "workflows" / "ci.yml"
    ).read_text(encoding="utf-8")


def test_t02_named_hotspots_and_extracted_surfaces():
    expected_lines = {
        "app/services/repos.py": 1400,
        "app/services/turn_workflow_service.py": 771,
        "app/services/game_mutation_service.py": 312,
        "app/intelligence/adjudication.py": 163,
        "app/services/repo_helpers.py": 500,
        "app/services/turn_workflow_display.py": 323,
        "app/services/turn_workflow_projection.py": 156,
    }
    assert {
        relative: len((ROOT / relative).read_text(encoding="utf-8").splitlines())
        for relative in expected_lines
    } == expected_lines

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


def test_t02_t04_consultant_candidate_counts():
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

    assert len(getattr_calls) == 118
    assert set(callable_getattr_calls) == {
        ("app/services/action_economy_service.py", 109),
        ("app/intelligence/tools/attack.py", 227),
        ("app/services/turn_draft_service.py", 81),
        ("app/services/turn_plan_guide.py", 36),
        ("app/services/turn_workflow_service.py", 308),
        ("app/services/turn_workflow_service.py", 386),
        ("app/services/turn_workflow_service.py", 721),
        ("app/services/turn_workflow_service.py", 733),
        ("app/services/turn_workflow_service.py", 765),
    }
    assert len(broad_handlers) == 47
    assert silent_swallow_locations == [
        ("app/services/encounter_transitions.py", 87),
        ("app/services/encounter_transitions.py", 95),
        ("app/services/tool_service.py", 331),
        ("app/services/tool_service.py", 337),
        ("app/services/tool_service.py", 346),
        ("app/services/turn_workflow_service.py", 276),
    ]
    assert (
        sum(
            len(handler.body) == 1
            and isinstance(handler.body[0], ast.Expr)
            and isinstance(handler.body[0].value, ast.Call)
            and ast.unparse(handler.body[0].value.func).startswith("logger.")
            for _, _, handler in broad_handlers
        )
        == 10
    )
    assert len(any_arguments) == 287
    collaborator_arguments = {
        ("app/services/action_economy_service.py", "__init__", "store"),
        ("app/services/action_economy_service.py", "__init__", "session_store"),
        ("app/services/turn_draft_service.py", "__init__", "store"),
        ("app/services/turn_draft_service.py", "__init__", "preview_collaborator"),
        ("app/services/turn_draft_service.py", "__init__", "plan_guide"),
        ("app/services/turn_draft_service.py", "__init__", "tool_service"),
        ("app/services/turn_draft_service.py", "preview", "collaborator"),
        ("app/services/turn_plan_guide.py", "__init__", "inference"),
        ("app/services/turn_plan_guide.py", "__init__", "rules_lookup"),
        ("app/services/turn_workflow_service.py", "__init__", "world_store"),
        ("app/services/turn_workflow_service.py", "__init__", "action_economy"),
        ("app/services/turn_workflow_service.py", "__init__", "draft_service"),
        ("app/services/turn_workflow_service.py", "__init__", "rng"),
        ("app/services/turn_workflow_service.py", "__init__", "plan_guide"),
        ("app/services/turn_workflow_display.py", "display_narration", "tool_service"),
        ("app/services/turn_workflow_display.py", "display_narration", "store"),
        ("app/services/turn_workflow_display.py", "display_narration", "pipeline"),
        ("app/services/turn_workflow_display.py", "save_display_state", "store"),
        ("app/services/turn_workflow_display.py", "record_display_failure", "store"),
    }
    assert collaborator_arguments <= set(any_arguments)
    assert len(collaborator_arguments) == 19


def test_t04_alias_candidates_are_not_registries_or_typing_assignments():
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
    assert actual_aliases == {
        "add_condition_mutator": "apply_add_condition",
        "damage_mutator": "apply_damage",
        "heal_mutator": "apply_heal",
        "level_up_mutator": "apply_level_up",
        "remove_condition_mutator": "apply_remove_condition",
        "temp_hp_mutator": "apply_temp_hp",
    }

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
            "guide",
            "resolve",
            "generate",
            "commit_turn",
        }
    } == {
        ("app/services/character_mutations.py", "damage_mutator", "apply_damage"),
        ("app/services/character_mutations.py", "heal_mutator", "apply_heal"),
        ("app/services/character_mutations.py", "temp_hp_mutator", "apply_temp_hp"),
        ("app/services/character_mutations.py", "add_condition_mutator", "apply_add_condition"),
        (
            "app/services/character_mutations.py",
            "remove_condition_mutator",
            "apply_remove_condition",
        ),
        ("app/services/character_mutations.py", "level_up_mutator", "apply_level_up"),
        ("app/services/action_economy_service.py", "prepare_whole_plan", "prepare_plan"),
        ("app/services/game_mutation_workflow.py", "execute_workflow", "execute"),
        ("app/services/turn_plan_guide.py", "guide", "plan"),
        ("app/services/turn_plan_guide.py", "resolve", "plan"),
        ("app/services/turn_plan_guide.py", "generate", "plan"),
        ("app/services/turn_workflow_service.py", "commit_turn", "commit_draft"),
    }

    economy = (APP / "services" / "action_economy_service.py").read_text(encoding="utf-8")
    assert "prepare_whole_plan = prepare_plan" in economy
    build_services = (APP / "services" / "build_services.py").read_text(encoding="utf-8")
    assert "turn.draft_service = draft" in build_services
    assert "turn.draft = draft" in build_services
    assert "turn.turn_draft = draft" in build_services
    game_mutation = (APP / "services" / "game_mutation_service.py").read_text(encoding="utf-8")
    assert "TypedMutator =" in game_mutation
    assert "TYPE_REGISTRY: " in game_mutation


def test_t03_review_snapshots_ownership_and_stop_conditions():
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
