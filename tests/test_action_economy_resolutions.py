from app.models.action_economy.actors import NPCProfile
from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_resolutions import resolve_check, resolve_save
from app.services.action_economy.action_economy_service import ActionEconomyService


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.values.pop(0)


def test_check_save_server_modifiers_dc_and_advantage_are_deterministic():
    character = Character(
        identity={"name": "Hero"},
        progression={"classes": [{"class_slug": "fighter", "level": 5}]},
        abilities={"strength": 16, "dexterity": 14, "wisdom": 12},
        proficiencies={
            "expertise": {"perception"},
            "saving_throws": {"wisdom"},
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
        identity={"name": "Hero"},
        progression={"classes": [{"class_slug": "fighter", "level": 3}]},
        abilities={"dexterity": 16},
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
        npc_profile=NPCProfile(
            skills={"misc_save_bonuses": {"dexterity": 4}},
        ),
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
    character = Character(
        identity={"name": "Hero"},
        progression={"classes": [{"class_slug": "fighter", "level": 1}]},
        abilities={"wisdom": 14},
    )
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
    encounter.actor_economies["hero"].movement.walk_remaining = 35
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


def test_canonical_move_outcomes_are_deterministic_without_mutation():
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
    encounter.actor_economies["hero"].movement.walk_remaining = 35
    canonical = Character.model_validate(
        {
            "identity": {"name": "Hero"},
            "economy_profile": {"combat_stats": {"speed_walk": 35}},
        }
    )
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[{"kind": "move", "distance_feet": 15}],
    )
    encounter_before = encounter.model_dump(mode="json")
    canonical_before = canonical.model_dump(mode="json")

    canonical_result = ActionEconomyService().preview(plan, encounter, character=canonical)

    assert canonical_result.encounter.actor_economies["hero"].movement.walk_remaining == 20
    assert encounter.model_dump(mode="json") == encounter_before
    assert canonical.model_dump(mode="json") == canonical_before
