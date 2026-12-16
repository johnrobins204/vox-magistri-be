import copy

import pytest

from app.intelligence.tools import ToolError, attack
from app.intelligence.tools.attack import run
from app.models.encounter import CombatParticipant, EncounterState
from app.repos import SqliteSessionStore
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.game_mutation_service import GameMutationService
from app.services.game_mutation_workflow import (
    ATTACK_DAMAGE_COMPENSATION,
    ATTACK_DAMAGE_WORKFLOW,
    GameMutationWorkflow,
)
from app.services.tool_service import ToolService


def character():
    return {
        "id": "char-1",
        "identity": {"name": "Aria"},
        "progression": {"classes": [{"class_slug": "fighter", "level": 1}]},
        "hit_points": {"current": 10, "maximum": 20, "temporary": 0},
        "conditions": [],
        "abilities": {
            "strength": 12,
            "dexterity": 16,
            "constitution": 13,
            "intelligence": 11,
            "wisdom": 15,
            "charisma": 10,
        },
    }


def encounter():
    participant = CombatParticipant(
        id="part-linked",
        name="Aria",
        side="player",
        initiative=15,
        hp_current=10,
        hp_max=20,
        conditions=[],
        character_link=True,
    )
    return EncounterState(
        id="enc-1",
        participants=[participant],
        active_participant_id=participant.id,
    ).model_dump(mode="json")


@pytest.fixture
def store():
    value = SqliteSessionStore(":memory:")
    value.create_session("s-1", character())
    value.save_encounter("s-1", encounter())
    yield value
    value.close()


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, a, b):
        self.calls.append((a, b))
        return self.values.pop(0)


def weapon():
    from app.reference.weapons import Weapon

    return Weapon(
        id="longsword",
        name="Longsword",
        edition="5.5e",
        source="SRD",
        publisher=None,
        third_party=False,
        source_key="srd",
        damage_dice="1d8",
        damage_type="slashing",
        properties=["Versatile"],
        range=0,
        long_range=0,
        distance_unit=None,
        is_simple=False,
        is_improvised=False,
    )


def attack_context(store, rng, **overrides):
    mutation = GameMutationService(store)
    workflow = GameMutationWorkflow(mutation, store)
    context = {
        "rng": rng,
        "store": store,
        "session_id": "s-1",
        "target_id": "part-linked",
        "mutation": mutation,
        "mutation_workflow": workflow,
        "reference": {"weapons": [weapon()]},
    }
    context.update(overrides)
    return context


def test_attack_tool_never_writes_when_mutation_context_is_present(store):
    result = run("Longsword vs 12", attack_context(store, ScriptedRng([14, 5])))

    assert result["meta"]["committed"] is False
    assert result["meta"]["pending_effect"] is None
    assert store.get_character("s-1")["hit_points"]["current"] == 10
    assert store.list_mutation_audit("s-1") == []


def test_client_context_cannot_override_server_target_session_or_source(store):
    context = attack_context(store, ScriptedRng([14, 5]))
    tool_service = ToolService(default_context=context, discover_on_init=False)
    tool_service.register_tool("attack", attack.run, attack)

    result = tool_service.invoke(
        "attack",
        "Longsword vs 12",
        client_context={
            "target_id": "missing",
            "session_id": "missing",
            "source": "rest",
            "mutation": "client",
        },
    )
    assert result["meta"]["committed"] is False
    assert store.get_character("s-1")["hit_points"]["current"] == 10


def test_direct_combat_attack_uses_one_server_plan_and_commits_once(store):
    economy = ActionEconomyService(store=store)
    context = attack_context(store, ScriptedRng([14, 5]))
    context["action_economy"] = economy
    context["actor_id"] = "part-linked"
    tool_service = ToolService(default_context=context, discover_on_init=False)
    tool_service.register_tool("attack", attack.run, attack)

    result = tool_service.invoke(
        "attack",
        "Longsword vs 12",
        client_context={
            "target_id": "missing",
            "session_id": "missing",
            "actor_id": "missing",
            "action_economy": "client",
        },
    )

    assert result["meta"]["committed"] is True
    assert result["meta"]["pending_effect"] is None
    assert store.get_character("s-1")["hit_points"]["current"] == 4
    assert len(store.list_mutation_audit("s-1")) == 1


def test_miss_does_not_commit(store):
    before = copy.deepcopy(store.get_character("s-1"))
    result = run("Longsword vs 12", attack_context(store, ScriptedRng([3])))
    assert result["meta"]["committed"] is False
    assert result["meta"]["damage"] is None
    assert store.get_character("s-1") == before
    assert store.list_mutation_audit("s-1") == []


def test_zero_damage_does_not_commit(store):
    character_data = copy.deepcopy(store.get_character("s-1"))
    character_data["abilities"]["strength"] = 1
    store.commit_mutation(
        "s-1",
        character=character_data,
        audit={
            "source": "rest",
            "command": "zero-damage-setup",
            "target_type": "character",
            "target_id": "char-1",
            "outcome": "success",
            "reason": "test setup",
        },
    )
    before = copy.deepcopy(store.get_character("s-1"))
    audit_before = store.list_mutation_audit("s-1")
    context = attack_context(store, ScriptedRng([20, 1, 1]))
    context["reference"]["weapons"][0].properties = []

    result = run("Longsword vs 12", context)
    assert result["meta"]["damage"] == 0
    assert store.get_character("s-1") == before
    assert store.list_mutation_audit("s-1") == audit_before


def test_storage_and_invariant_failures_are_tool_safe(store):
    workflow = GameMutationWorkflow(GameMutationService(store), store)

    with pytest.raises(ToolError, match="Session not found"):
        workflow.execute_attack("missing", 1, "part-linked")
    with pytest.raises(ToolError, match="Target not found"):
        workflow.execute_attack("s-1", 1, "missing")

    store.close()
    with pytest.raises(ToolError, match="Mutation could not be committed"):
        workflow.execute_attack("s-1", 1, "part-linked")


def test_unapproved_workflow_and_command_are_rejected_without_writes(store):
    workflow = GameMutationWorkflow(GameMutationService(store), store)

    with pytest.raises(ToolError, match="Workflow is not approved"):
        workflow.execute(
            "client-workflow", "s-1", "combat.damage", target_id="part-linked", amount=1
        )
    with pytest.raises(ToolError, match="Mutation command is not approved"):
        workflow.execute(
            ATTACK_DAMAGE_WORKFLOW,
            "s-1",
            "character.damage",
            target_id="part-linked",
            amount=1,
        )

    assert store.get_character("s-1")["hit_points"]["current"] == 10
    assert store.list_mutation_audit("s-1") == []


def test_attack_reports_missing_server_preconditions_without_claiming_commit(store):
    for missing in ("session_id", "target_id"):
        context = attack_context(store, ScriptedRng([14, 5]))
        context["mutation_required"] = True
        if missing == "session_id":
            context.pop(missing)
        else:
            context.pop(missing)
            store.save_encounter("s-1", None)
        before = copy.deepcopy(store.get_character("s-1"))
        if missing == "session_id":
            with pytest.raises(ToolError, match="No character"):
                run("Longsword vs 12", context)
        else:
            result = run("Longsword vs 12", context)
            assert result["meta"]["committed"] is False

        assert store.get_character("s-1") == before
        assert store.list_mutation_audit("s-1") == []
        store.save_encounter("s-1", encounter())


def test_single_step_workflow_has_no_compensation(store):
    workflow = GameMutationWorkflow(GameMutationService(store), store)
    assert ATTACK_DAMAGE_WORKFLOW == "attack-damage-commit"
    assert ATTACK_DAMAGE_COMPENSATION is None
    assert workflow.compensation is None
