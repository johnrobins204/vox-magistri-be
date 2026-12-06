from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy_resolutions import resolve_check, resolve_save
from app.services.action_economy_service import ActionEconomyService


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.values.pop(0)


def test_check_save_server_modifiers_dc_and_advantage_are_deterministic():
    character = Character(
        name="Hero",
        level=5,
        abilities={"STR": 16, "DEX": 14, "WIS": 12},
        economy_profile={
            "proficiencies": {"skills": {"perception": "expertise"}},
            "checks_and_saves": {"wisdom": {"save_proficient": True}},
        },
    )
    rng = ScriptedRng([7, 15])
    result = resolve_check(
        {"ability": "wisdom", "skill": "perception", "dc": 15},
        character,
        None,
        rng,
        advantage=True,
    )
    assert result["success"] is True
    assert result["dc"] == 15
    assert result["mode"] == "advantage"
    assert result["roll"]["meta"]["total"] == 22
    assert result["modifier"] == 7

    save = resolve_save(
        {"ability": "wisdom", "dc": 14},
        character,
        None,
        ScriptedRng([10]),
    )
    assert save["success"] is True
    assert save["modifier"] == 4


def test_linked_check_reads_character_unlinked_reads_participant_no_mutation():
    character = Character(
        name="Hero",
        level=3,
        abilities={"DEX": 16},
    )
    linked = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    npc = CombatParticipant(
        id="wolf",
        name="Wolf",
        side="hostile",
        initiative=10,
        hp_current=10,
        hp_max=10,
        npc_profile={
            "checks_and_saves": {"dexterity": {"misc_bonus": 4}},
        },
    )
    npc_encounter = EncounterState(participants=[npc], active_participant_id="wolf")

    character_before = character.model_dump(mode="json")
    linked_result = resolve_check(
        {"ability": "dexterity", "dc": 10},
        character,
        linked.npc_profile,
        ScriptedRng([10]),
    )
    npc_result = resolve_check(
        {"ability": "dexterity", "dc": 10},
        None,
        npc.npc_profile,
        ScriptedRng([10]),
    )
    assert linked_result["modifier"] == 3
    assert npc_result["modifier"] == 4
    assert character.model_dump(mode="json") == character_before
    assert npc_encounter.model_dump(mode="json") == npc_encounter.model_dump(mode="json")


def test_preview_resolves_checks_and_saves_on_copies():
    character = Character(name="Hero", level=1, abilities={"WIS": 14})
    participant = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    encounter = EncounterState(participants=[participant], active_participant_id="hero")
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[
            {"kind": "check", "ability": "wisdom", "skill": "perception", "dc": 10},
            {"kind": "save", "ability": "wisdom", "dc": 10},
        ],
    )
    service = ActionEconomyService()
    before = encounter.model_dump(mode="json")
    result = service.preview(plan, encounter, character=character, rng=ScriptedRng([12, 12]))
    assert [step.resolution["success"] for step in result.resolved_steps] == [True, True]
    assert encounter.model_dump(mode="json") == before
