from app.models.action_economy import ParticipantEconomyState
from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.services.encounter_transitions import advance_turn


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
        character=Character(name="Hero", economy_profile={"combat_stats": {"speed_walk": 35}}),
    )

    goblin = advanced.actor_economies["goblin"]
    assert goblin.movement.walk_remaining == 30
    assert goblin.action_remaining == 1
    assert goblin.bonus_remaining == 1
    assert goblin.reaction_remaining == 1
    assert advanced.actor_economies["hero"].reaction_remaining == 0


def test_legacy_actor_state_is_initialized_once():
    state = encounter()
    state.actor_economies = {}
    # Encounter model validation normally initializes missing entries.
    advanced = advance_turn(state)
    assert set(advanced.actor_economies) == {"hero", "goblin"}
    assert isinstance(advanced.actor_economies["goblin"], ParticipantEconomyState)
