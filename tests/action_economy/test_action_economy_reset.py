from app.models.action_economy import NPCProfile, ParticipantEconomyState
from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.services.encounter_transitions import advance_turn


def character_document(name="Hero"):
    return {
        "identity": {
            "species_slug": "",
            "subspecies_slug": "",
            "background_slug": "",
            "alignment": None,
            "pronouns": "",
            "name": name,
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
    }


def npc_profile_document():
    return {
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
            "inventory_charges": {},
        },
    }


def encounter():
    first = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=20,
        hp_max=20,
        character_link=True,
    )
    second = CombatParticipant(
        id="goblin",
        name="Goblin",
        side="hostile",
        initiative=10,
        hp_current=7,
        hp_max=7,
        npc_profile=npc_profile_document(),
    )
    state = EncounterState(
        participants=[first, second],
        active_participant_id="hero",
        ruleset="5.5e",
    )
    state.actor_economies["hero"].movement.walk_remaining = 5
    state.actor_economies["hero"].finite.action_remaining = 0
    state.actor_economies["hero"].finite.bonus_remaining = 0
    state.actor_economies["hero"].finite.reaction_remaining = 0
    state.actor_economies["goblin"].finite.reaction_remaining = 0
    return state


def test_advance_turn_resets_only_next_actor_turn_resources():
    state = encounter()
    advanced = advance_turn(
        state,
        character=Character.model_validate(
            {
                **character_document(),
                "economy_profile": {
                    "combat_stats": {
                        **npc_profile_document()["combat_stats"],
                        "speed_walk": 35,
                    },
                    "resources": {
                        "features": {},
                        "inventory_charges": {},
                    },
                },
            }
        ),
    )

    goblin = advanced.actor_economies["goblin"]
    assert goblin.movement.walk_remaining == 30
    assert goblin.finite.action_remaining == 1
    assert goblin.finite.bonus_remaining == 1
    assert goblin.finite.reaction_remaining == 1
    assert advanced.actor_economies["hero"].finite.reaction_remaining == 0


def test_missing_actor_state_is_initialized_once():
    state = encounter()
    state.actor_economies = {}
    # Encounter model validation normally initializes missing entries.
    advanced = advance_turn(state)
    assert set(advanced.actor_economies) == {"hero", "goblin"}
    assert isinstance(advanced.actor_economies["goblin"], ParticipantEconomyState)


def test_advance_turn_recharges_only_the_next_participant_owner():
    hero = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=20,
        hp_max=20,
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
            **npc_profile_document(),
            "resources": {
                "features": {
                    "nimble": {
                        "remaining": 0,
                        "maximum": 1,
                        "recharge_on": "turn",
                    },
                },
                "inventory_charges": {},
            },
            "combat_stats": {
                **npc_profile_document()["combat_stats"],
                "speed_walk": 40,
            },
        },
    )
    state = EncounterState(participants=[hero, goblin], active_participant_id="hero")
    character = Character.model_validate(
        {
            **character_document(),
            "economy_profile": {
                "combat_stats": npc_profile_document()["combat_stats"],
                "resources": {
                    "features": {
                        "heroic": {
                            "remaining": 0,
                            "maximum": 1,
                            "recharge_on": "turn",
                        },
                    },
                    "inventory_charges": {},
                },
            },
        }
    )

    advanced = advance_turn(state, character=character)

    assert advanced.participants[1].npc_profile.resources.features["nimble"].remaining == 1
    assert character.economy_profile.resources.features["heroic"].remaining == 0
    assert advanced.actor_economies["goblin"].movement.walk_remaining == 40


def test_executor_end_turn_recharges_resolved_next_actor_resource():
    from app.schemas.action_economy import ActionEconomyPlan
    from app.services.action_economy.action_economy_executor import execute_plan

    state = encounter()
    goblin = next(participant for participant in state.participants if participant.id == "goblin")
    goblin.npc_profile = NPCProfile.model_validate(
        {
            **npc_profile_document(),
            "resources": {
                "features": {
                    "nimble": {
                        "remaining": 0,
                        "maximum": 1,
                        "recharge_on": "turn",
                    },
                },
                "inventory_charges": {},
            },
        }
    )
    before = state.model_dump(mode="json")

    result = execute_plan(
        ActionEconomyPlan(actor_id="hero", steps=[{"kind": "end-turn"}]),
        state,
        character=Character.model_validate(character_document()),
    )

    assert result.encounter.active_participant_id == "goblin"
    assert result.encounter.participants[1].npc_profile.resources.features["nimble"].remaining == 1
    assert state.model_dump(mode="json") == before
