from copy import deepcopy

import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_executor import execute_plan
from app.services.action_economy.action_economy_transitions import ActionEconomyError


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.values.pop(0)


def character() -> Character:
    return Character.model_validate(
        {
            "identity": {
                "species_slug": "",
                "subspecies_slug": "",
                "background_slug": "",
                "alignment": None,
                "pronouns": "",
                "name": "Hero",
                "age": "",
                "height": "",
                "weight": "",
                "eyes": "",
                "skin": "",
                "hair": "",
                "appearance": "",
                "personality_traits": [],
                "ideals": [],
                "bonds": [],
                "flaws": [],
                "backstory": "",
            },
            "hit_points": {
                "current": 10,
                "maximum": 10,
                "temporary": 0,
                "hit_dice_current": {},
                "hit_dice_max": {},
                "death_successes": 0,
                "death_failures": 0,
            },
            "abilities": {
                "strength": 10,
                "dexterity": 16,
                "constitution": 10,
                "intelligence": 10,
                "wisdom": 10,
                "charisma": 10,
            },
            "proficiencies": {
                "saving_throws": [],
                "half_skills": [],
                "skills": [],
                "expertise": [],
                "armor": [],
                "weapons": [],
                "tools": [],
                "languages": ["Common"],
            },
            "progression": {
                "classes": [],
                "xp": 0,
                "milestone_leveling": True,
                "feats": [],
            },
            "skills": {
                "misc_skill_bonuses": {},
                "misc_save_bonuses": {},
                "passive_bonuses": {},
            },
            "spellcasting": {
                "spellcasting_ability": None,
                "slots": {
                    1: {
                        "slot_level": 1,
                        "max_slots": 1,
                        "used_slots": 0,
                    }
                },
                "pact_slots": None,
                "spells": [
                    {
                        "spell_slug": "magic-missile",
                        "prepared": True,
                        "always_prepared": False,
                    }
                ],
                "dc_bonus": 0,
                "attack_bonus": 0,
            },
            "economy_profile": {
                "combat_stats": {
                    "speed_walk": 30,
                    "speed_fly": 0,
                    "speed_swim": 0,
                    "speed_climb": 0,
                    "speed_burrow": 0,
                    "armor_class": 10,
                    "initiative_bonus": 0,
                    "passive_perception": 10,
                    "passive_investigation": 10,
                    "passive_insight": 10,
                },
                "resources": {
                    "features": {
                        "ki": {
                            "remaining": 1,
                            "maximum": 1,
                            "recharge_on": "turn",
                        },
                    },
                    "inventory_charges": {
                        "ki-point": {
                            "remaining": 1,
                            "maximum": 1,
                            "recharge_on": "none",
                        },
                    },
                },
            },
        }
    )


def encounter() -> EncounterState:
    hero = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    goblin = CombatParticipant(
        id="goblin",
        name="Goblin",
        side="hostile",
        initiative=10,
        hp_current=7,
        hp_max=7,
        npc_profile={
            "abilities": {
                "strength": 10,
                "dexterity": 10,
                "constitution": 10,
                "intelligence": 10,
                "wisdom": 10,
                "charisma": 10,
            },
            "progression": {
                "classes": [],
                "xp": 0,
                "milestone_leveling": True,
                "feats": [],
            },
            "proficiencies": {
                "saving_throws": [],
                "half_skills": [],
                "skills": [],
                "expertise": [],
                "armor": [],
                "weapons": [],
                "tools": [],
                "languages": ["Common"],
            },
            "skills": {
                "misc_skill_bonuses": {},
                "misc_save_bonuses": {},
                "passive_bonuses": {},
            },
            "spellcasting": {
                "spellcasting_ability": None,
                "slots": {},
                "pact_slots": None,
                "spells": [],
                "dc_bonus": 0,
                "attack_bonus": 0,
            },
            "combat_stats": {
                "speed_walk": 30,
                "speed_fly": 0,
                "speed_swim": 0,
                "speed_climb": 0,
                "speed_burrow": 0,
                "armor_class": 10,
                "initiative_bonus": 0,
                "passive_perception": 10,
                "passive_investigation": 10,
                "passive_insight": 10,
            },
            "resources": {
                "features": {},
                "inventory_charges": {
                    "ki-point": {
                        "remaining": 1,
                        "maximum": 1,
                        "recharge_on": "none",
                    },
                },
            },
        },
    )
    state = EncounterState(
        participants=[hero, goblin],
        active_participant_id="hero",
    )
    state.actor_economies["hero"].movement.walk_remaining = 30
    return state


def test_execute_plan_is_ordered_copy_first_and_equivalent_to_service():
    from app.services.action_economy.action_economy_service import ActionEconomyService

    state = encounter()
    actor = character()
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[
            {"kind": "move", "distance_feet": 5},
            {"kind": "check", "ability": "dexterity", "dc": 5},
            {"kind": "cast", "spell_id": "magic-missile"},
            {"kind": "resource", "resource_id": "ki-point"},
        ],
    )
    state_before = state.model_dump(mode="json")
    actor_before = actor.model_dump(mode="json")
    rng = ScriptedRng([12])

    direct = execute_plan(
        plan,
        state,
        character=actor,
        rng=rng,
        finalize_end_turn=False,
    )
    service = ActionEconomyService().preview(
        plan,
        state,
        character=actor,
        rng=ScriptedRng([12]),
    )

    assert direct == service
    assert [step.kind for step in direct.resolved_steps] == [
        "move",
        "check",
        "cast",
        "resource",
    ]
    assert direct.encounter.actor_economies["hero"].movement.walk_remaining == 25
    assert direct.character is not None
    assert direct.character.spellcasting.slots[1].remaining == 0
    assert direct.character.economy_profile.resources.remaining("ki-point") == 0
    assert state.model_dump(mode="json") == state_before
    assert actor.model_dump(mode="json") == actor_before


@pytest.mark.parametrize(
    "plan",
    [
        ActionEconomyPlan(actor_id="hero", steps=[{"kind": "action", "action_id": "missing"}]),
        ActionEconomyPlan(
            actor_id="hero",
            steps=[
                {"kind": "action", "action_id": "attack"},
                {"kind": "action", "action_id": "dash"},
            ],
        ),
        ActionEconomyPlan(
            actor_id="hero",
            steps=[{"kind": "resource", "resource_id": "ki-point"}],
        ),
    ],
)
def test_static_failures_happen_before_rng_and_preserve_every_input(plan):
    state = encounter()
    actor = character()
    state.actor_economies["hero"].finite.action_remaining = 1
    if plan.steps[0].kind == "resource":
        state.actor_economies["goblin"].finite.action_remaining = 0
        actor.economy_profile.resources.inventory_charges["ki-point"].remaining = 0
    state_before = state.model_dump(mode="json")
    actor_before = actor.model_dump(mode="json")
    plan_before = deepcopy(plan.model_dump(mode="json"))
    rng = ScriptedRng([10])

    with pytest.raises(ActionEconomyError):
        execute_plan(
            plan,
            state,
            character=actor,
            rng=rng,
            resolve=True,
        )

    assert rng.calls == []
    assert state.model_dump(mode="json") == state_before
    assert actor.model_dump(mode="json") == actor_before
    assert plan.model_dump(mode="json") == plan_before


def test_static_failure_after_rolling_step_does_not_use_rng():
    state = encounter()
    actor = character()
    actor.economy_profile.resources.inventory_charges["ki-point"].remaining = 0
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[
            {"kind": "check", "ability": "dexterity", "dc": 5},
            {"kind": "resource", "resource_id": "ki-point"},
        ],
    )
    rng = ScriptedRng([10])

    with pytest.raises(ActionEconomyError, match="resource exhausted"):
        execute_plan(plan, state, character=actor, rng=rng)

    assert rng.calls == []


def test_unlinked_actor_mutates_only_copied_npc_profile():
    state = encounter()
    state.active_participant_id = "goblin"
    state.actor_economies["goblin"].movement.walk_remaining = 40
    actor = character()
    plan = ActionEconomyPlan(
        actor_id="goblin",
        steps=[{"kind": "resource", "resource_id": "ki-point"}],
    )
    state_before = state.model_dump(mode="json")
    actor_before = actor.model_dump(mode="json")

    result = execute_plan(
        plan,
        state,
        character=actor,
        finalize_end_turn=False,
    )

    assert result.character == actor
    assert result.npc_profile is not None
    assert result.npc_profile.resources.remaining("ki-point") == 0
    assert state.model_dump(mode="json") == state_before
    assert actor.model_dump(mode="json") == actor_before


def test_end_turn_uses_updated_actor_and_applies_copied_pending_damage():
    state = encounter()
    actor = character()
    actor.economy_profile.resources = actor.economy_profile.resources.spend("ki", 1)
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[
            {"kind": "resource", "resource_id": "ki-point"},
            {"kind": "end-turn"},
        ],
    )
    state_before = state.model_dump(mode="json")
    actor_before = actor.model_dump(mode="json")

    result = execute_plan(
        plan,
        state,
        character=actor,
        pending_effects=[{"kind": "combat.damage", "amount": 3, "target_id": "goblin"}],
    )

    assert result.encounter.active_participant_id == "goblin"
    assert result.encounter.round == 1
    assert result.encounter.participants[1].hp_current == 4
    assert result.encounter.participants[1].npc_profile.resources.remaining("ki-point") == 1
    assert result.character is not None
    assert result.character.economy_profile.resources.remaining("ki") == 0
    assert state.model_dump(mode="json") == state_before
    assert actor.model_dump(mode="json") == actor_before


@pytest.mark.parametrize("linked", [True, False])
def test_executor_rejects_missing_exact_actor_before_rng(linked):
    state = encounter()
    participant = state.participants[0] if linked else state.participants[1]
    state = state.model_copy(
        update={
            "participants": [
                (
                    participant.model_copy(update={"npc_profile": None} if not linked else {})
                    if item.id == participant.id
                    else item.model_copy(deep=True)
                )
                for item in state.participants
            ]
        },
        deep=True,
    )
    actor_id = participant.id
    state.active_participant_id = actor_id
    state.actor_economies[actor_id].movement.walk_remaining = 30
    rng = ScriptedRng([10])

    with pytest.raises(ActionEconomyError):
        execute_plan(
            ActionEconomyPlan(
                actor_id=actor_id,
                steps=[{"kind": "check", "ability": "dexterity", "dc": 5}],
            ),
            state,
            character=None if linked else character(),
            rng=rng,
        )

    assert rng.calls == []


def test_executor_cannot_disable_exact_actor_resolution():
    state = encounter()
    rng = ScriptedRng([10])

    with pytest.raises(ActionEconomyError, match="actor resolution"):
        execute_plan(
            ActionEconomyPlan(
                actor_id="goblin",
                steps=[{"kind": "resource", "resource_id": "ki-point"}],
            ),
            state,
            character=character(),
            rng=rng,
            require_actor=False,
        )

    assert rng.calls == []
