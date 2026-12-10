"""SPEC-0047 WP-7 cleanup surface regressions (T-7.1)."""

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"
REMOVED_LOCAL_ALIASES = {
    "add_condition_mutator",
    "damage_mutator",
    "heal_mutator",
    "level_up_mutator",
    "remove_condition_mutator",
    "temp_hp_mutator",
    "prepare_whole_plan",
    "execute_workflow",
}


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


def test_proven_local_runtime_aliases_have_no_internal_identifier_uses():
    for root in (APP, ROOT / "tests"):
        for path in root.rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            identifiers = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)} | {
                node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)
            }
            assert identifiers.isdisjoint(REMOVED_LOCAL_ALIASES), path

    for path in (ROOT / "frontend" / "src").rglob("*"):
        if not path.is_file() or path.suffix not in {".js", ".jsx", ".ts", ".tsx"}:
            continue
        source = path.read_text(encoding="utf-8")
        assert all(alias not in source for alias in REMOVED_LOCAL_ALIASES), path


def test_removed_aliases_are_not_reexported_and_canonical_names_remain():
    mutations = ast.parse(_source("app/services/character_mutations.py"))
    exports = next(
        node.value
        for node in mutations.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "__all__" for target in node.targets)
    )
    exported_names = {
        element.value
        for element in exports.elts
        if isinstance(element, ast.Constant) and isinstance(element.value, str)
    }
    assert REMOVED_LOCAL_ALIASES.isdisjoint(exported_names)
    assert {
        "apply_add_condition",
        "apply_damage",
        "apply_heal",
        "apply_level_up",
        "apply_remove_condition",
        "apply_temp_hp",
    } <= exported_names

    economy = ast.parse(_source("app/services/action_economy_service.py"))
    service = next(
        node
        for node in economy.body
        if isinstance(node, ast.ClassDef) and node.name == "ActionEconomyService"
    )
    methods = {node.name for node in service.body if isinstance(node, ast.FunctionDef)}
    assert "prepare_plan" in methods
    assert "prepare_whole_plan" not in methods


def test_workflow_draft_wiring_has_no_dynamic_compatibility_attributes():
    build = ast.parse(_source("app/services/build_services.py"))
    workflow_assignments = {
        target.attr
        for node in ast.walk(build)
        if isinstance(node, ast.Assign)
        for target in node.targets
        if isinstance(target, ast.Attribute)
        and isinstance(target.value, ast.Name)
        and target.value.id == "turn"
    }
    assert workflow_assignments.isdisjoint({"draft", "draft_service", "turn_draft"})

    constructor_calls = [
        node
        for node in ast.walk(build)
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "TurnWorkflowService"
    ]
    assert len(constructor_calls) == 1
    assert [keyword.arg for keyword in constructor_calls[0].keywords].count("draft_service") == 1


def test_store_delegation_inventory_keeps_only_proven_compatibility_surface():
    repos = ast.parse(_source("app/services/repos.py"))
    store = next(
        node
        for node in repos.body
        if isinstance(node, ast.ClassDef) and node.name == "SqliteSessionStore"
    )
    store_methods = {
        node.name for node in store.body if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    protocol = next(
        node
        for node in ast.parse(_source("app/type_defs.py")).body
        if isinstance(node, ast.ClassDef) and node.name == "SessionStore"
    )
    protocol_methods = {
        node.name
        for node in protocol.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }

    assert {"commit_mutation", "save_mutation_result", "list_mutation_audit"} <= store_methods
    assert "list_mutation_audits" not in store_methods
    assert {"commit_mutation", "save_mutation_result", "list_mutation_audit"} <= protocol_methods
    assert "list_mutation_audits" not in protocol_methods


def test_proven_aliases_are_removed_without_removing_typing_constructs():
    actual_compatibility_assignments = {
        (str(path.relative_to(ROOT)), target.id, node.value.id)
        for path in APP.rglob("*.py")
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    assert all(
        assignment[1] not in {"execute_workflow", "commit_turn"}
        for assignment in actual_compatibility_assignments
    )

    mutations = ast.parse(_source("app/services/character_mutations.py"))
    assert any(
        isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "MUTATOR_REGISTRY"
        for node in mutations.body
    )

    game_mutation = ast.parse(_source("app/services/game_mutation_service.py"))
    assignments = {
        node.target.id: node
        for node in game_mutation.body
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name)
    }
    assert "TYPE_REGISTRY" in assignments
    assert any(
        isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "TypedMutator" for target in node.targets
        )
        for node in game_mutation.body
    )

    adjudication = ast.parse(_source("app/intelligence/adjudication.py"))
    assert any(
        isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "_ContractModel"
            for target in node.targets
        )
        for node in adjudication.body
    )


def test_wp5_getattr_inventory_separates_model_access_from_capability_probes():
    def getattr_names(relative: str) -> set[str]:
        tree = ast.parse(_source(relative))
        return {
            node.args[1].value
            for node in ast.walk(tree)
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "getattr"
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and isinstance(node.args[1].value, str)
            )
        }

    assert getattr_names("app/services/game_mutation_service.py") == set()
    assert getattr_names("app/services/turn_workflow_service.py") == {
        "get_turn_draft",
        "get_committed_turn",
        "get_encounter",
        "preflight",
        "code",
    }

    projection = ast.parse(_source("app/services/turn_workflow_projection.py"))
    assert not any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in {"getattr", "hasattr"}
        for node in ast.walk(projection)
    )


def test_s110_surface_has_no_silent_exception_swallow():
    pass_only_broad_handlers = []
    for path in APP.rglob("*.py"):
        for child in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not isinstance(child, ast.ExceptHandler):
                continue
            types = child.type.elts if isinstance(child.type, ast.Tuple) else [child.type]
            is_broad = child.type is None or any(
                isinstance(node, ast.Name) and node.id in {"Exception", "BaseException"}
                for node in types
            )
            if is_broad and len(child.body) == 1 and isinstance(child.body[0], ast.Pass):
                pass_only_broad_handlers.append((path.relative_to(ROOT).as_posix(), child.lineno))
    assert pass_only_broad_handlers == []


def test_mutation_workflow_keeps_one_failure_protocol():
    workflow = ast.parse(_source("app/services/game_mutation_workflow.py"))
    method = next(
        node
        for class_node in workflow.body
        if isinstance(class_node, ast.ClassDef) and class_node.name == "GameMutationWorkflow"
        for node in class_node.body
        if isinstance(node, ast.FunctionDef) and node.name == "execute_attack"
    )
    handler = next(node for node in method.body if isinstance(node, ast.Try)).handlers[-1]
    assert ast.unparse(handler.type) == "Exception"
    assert any(isinstance(node, ast.Raise) for node in ast.walk(handler))
    assert not any(isinstance(node, ast.Return) for node in ast.walk(handler))
    assert "logger.exception" in ast.unparse(handler)


def test_residual_module_aliases_are_exact_and_compatibility_owned():
    residual = {
        (str(path.relative_to(ROOT)), target.id, node.value.id)
        for path in APP.rglob("*.py")
        for node in ast.parse(path.read_text(encoding="utf-8")).body
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    assert residual == {
        ("app/intelligence/turn_plan.py", "TurnPlanError", "PlanningError"),
        ("app/intelligence/turn_plan.py", "TurnPlanContractError", "PlanningError"),
        ("app/intelligence/turn_plan.py", "parse_turn_plan_json", "parse_turn_plan_output"),
        ("app/models/action_economy.py", "FiniteActionState", "FiniteActionEconomy"),
        ("app/models/action_economy.py", "ActorEconomyState", "ParticipantEconomyState"),
        ("app/models/action_economy.py", "CharacterEconomyProfile", "PersistentEconomyProfile"),
        ("app/models/action_economy.py", "NPCResourceProfile", "NPCProfile"),
        ("app/models/action_economy.py", "CombatStats", "EconomyCombatStats"),
        ("app/schemas/mutations.py", "DamageMutation", "DamageCommand"),
        ("app/schemas/mutations.py", "HealMutation", "HealCommand"),
        ("app/schemas/mutations.py", "TempHpMutation", "TempHpCommand"),
        ("app/schemas/mutations.py", "AddConditionMutation", "AddConditionCommand"),
        ("app/schemas/mutations.py", "RemoveConditionMutation", "RemoveConditionCommand"),
        ("app/schemas/mutations.py", "LevelUpMutation", "LevelUpCommand"),
        ("app/schemas/mutations.py", "DamageMutationCommand", "DamageCommand"),
        ("app/schemas/mutations.py", "HealMutationCommand", "HealCommand"),
        ("app/schemas/mutations.py", "TempHpMutationCommand", "TempHpCommand"),
        ("app/schemas/mutations.py", "AddConditionMutationCommand", "AddConditionCommand"),
        ("app/schemas/mutations.py", "RemoveConditionMutationCommand", "RemoveConditionCommand"),
        ("app/schemas/mutations.py", "LevelUpMutationCommand", "LevelUpCommand"),
        ("app/schemas/mutations.py", "CharacterMutationUnion", "CharacterMutation"),
        ("app/schemas/mutations.py", "CharacterMutationCommand", "CharacterMutation"),
        ("app/schemas/turn_plan.py", "TurnPlanLookupMarker", "TurnPlanLookup"),
        (
            "app/services/action_economy_transitions.py",
            "ActionEconomyTransitionError",
            "ActionEconomyError",
        ),
        (
            "app/services/turn_draft_service.py",
            "TurnDraftLifecycleService",
            "TurnDraftService",
        ),
        ("app/services/turn_draft_service.py", "TurnDraftError", "TurnDraftServiceError"),
    }
