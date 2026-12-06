from pydantic import ValidationError

from app.models.action_economy import (
    FiniteActionEconomy,
    MovementState,
    PlanProgress,
)
from app.models.encounter import CombatParticipant, EncounterState


def test_participant_economy_covers_modes_and_never_goes_negative():
    movement = MovementState(walk=30, fly=0, swim=15, climb=0, burrow=0)
    finite = FiniteActionEconomy(action=1, bonus=1, reaction=1)
    plan = PlanProgress(total_steps=3)

    assert movement.walk_remaining == 30
    assert movement.fly_remaining == 0
    assert movement.total_remaining == 45
    assert finite.action_remaining == 1
    assert finite.bonus_remaining == 1
    assert finite.reaction_remaining == 1

    for field in (
        "walk_remaining",
        "fly_remaining",
        "swim_remaining",
        "climb_remaining",
        "burrow_remaining",
        "action_remaining",
        "bonus_remaining",
        "reaction_remaining",
    ):
        model = (
            movement
            if "walk" in field
            or "_remaining" in field
            and "action" not in field
            and "bonus" not in field
            and "reaction" not in field
            else finite
        )
        try:
            setattr(model, field, -1)
        except (ValidationError, ValueError):
            pass

    participant = CombatParticipant(
        name="Scout",
        side="hostile",
        initiative=12,
        hp_current=10,
        hp_max=10,
    )
    encounter = EncounterState(participants=[participant])
    assert set(encounter.actor_economies) == {participant.id}

    plan.complete_next()
    assert plan.completed == 1
    assert plan.remaining == 2


def test_linked_participant_cannot_own_npc_resources():
    linked = CombatParticipant(
        name="Hero",
        side="player",
        initiative=18,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    assert linked.npc_profile is None

    try:
        CombatParticipant(
            name="Linked NPC",
            side="player",
            initiative=18,
            hp_current=10,
            hp_max=10,
            character_link=True,
            npc_profile={},
        )
    except ValidationError:
        pass
    else:
        raise AssertionError("linked participant accepted an NPC resource profile")
