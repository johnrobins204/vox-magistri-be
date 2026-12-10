"""SPEC-0047 WP-7 cleanup surface regressions (T-7.1)."""

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"


def _source(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def test_proven_dead_modules_and_config_are_absent():
    assert not (APP / "services" / "tool_intent_resolver.py").exists()
    assert not (APP / "tst.py").exists()

    config_tree = ast.parse(_source("app/config.py"))
    ann_names = {
        node.target.id
        for node in ast.walk(config_tree)
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name)
    }
    assert "enable_auth" not in ann_names

    settings = json.loads((ROOT / "settings.json").read_text(encoding="utf-8"))
    assert "enable_auth" not in settings["auth"]


def test_inert_proposed_character_path_is_absent():
    forbidden = (
        "proposed_character_mutations",
        "proposed_character_consequences",
        "ProposedCharacterConsequence",
    )
    for relative in (
        "app/intelligence/adjudication.py",
        "app/services/adjudication_pipeline.py",
        "app/intelligence/tools/narrate.py",
        "app/schemas/adjudication.py",
    ):
        source = _source(relative)
        assert all(name not in source for name in forbidden)


def test_active_turn_plan_proposal_system_remains():
    source = _source("app/intelligence/turn_plan.py")
    tree = ast.parse(source)
    function_names = {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assert "parse_turn_plan_output" in function_names
    assert "TurnPlanProposal" in source
