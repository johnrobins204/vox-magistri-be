import pytest
from pydantic import ValidationError

from app.schemas.action_economy import (
    ActionEconomyPlan,
    MoveStep,
)


def test_closed_plan_steps_validate_and_reject_client_computation_fields():
    valid = [
        {"kind": "move", "distance_feet": 30},
        {"kind": "action", "action_id": "attack"},
        {"kind": "bonus", "action_id": "offhand-attack"},
        {"kind": "reaction", "action_id": "opportunity-attack"},
        {"kind": "check", "ability": "wisdom", "skill": "perception", "dc": 15},
        {"kind": "save", "ability": "dexterity", "dc": 14},
        {"kind": "cast", "spell_id": "magic-missile", "target_ids": ["goblin-1"]},
        {"kind": "resource", "resource_id": "spell-slot"},
        {"kind": "end-turn"},
    ]
    plan = ActionEconomyPlan(actor_id="actor-1", ruleset="5.5e", steps=valid)
    assert len(plan.steps) == 9
    assert isinstance(plan.steps[0], MoveStep)

    for forbidden in ("cost", "modifier", "roll", "remaining", "result", "reset"):
        with pytest.raises(ValidationError):
            ActionEconomyPlan(
                actor_id="actor-1",
                ruleset="5.5e",
                steps=[{"kind": "action", "action_id": "attack", forbidden: 1}],
            )
        with pytest.raises(ValidationError):
            ActionEconomyPlan(
                actor_id="actor-1",
                ruleset="5.5e",
                steps=[{"kind": "move", "distance_feet": 30, forbidden: 1}],
            )

    for step in (None, {}, {"kind": "unknown"}):
        with pytest.raises(ValidationError):
            ActionEconomyPlan(actor_id="actor-1", ruleset="5.5e", steps=[step])


def test_plan_bounds_order_identity_and_unique_end_turn():
    assert (
        len(ActionEconomyPlan(actor_id="actor", ruleset="5.5e", steps=[{"kind": "end-turn"}]).steps)
        == 1
    )

    steps = [{"kind": "move", "distance_feet": 5} for _ in range(20)]
    assert len(ActionEconomyPlan(actor_id="actor", ruleset="5.5e", steps=steps).steps) == 20

    for bad_steps in (
        [],
        [{"kind": "move", "distance_fees": 5}],
        [{"kind": "move", "distance_feet": 5} for _ in range(21)],
    ):
        with pytest.raises(ValidationError):
            ActionEconomyPlan(actor_id="actor", ruleset="5.5e", steps=bad_steps)

    with pytest.raises(ValidationError):
        ActionEconomyPlan(
            actor_id="actor",
            ruleset="5.5e",
            steps=[{"kind": "end-turn"}, {"kind": "end-turn"}],
        )
    with pytest.raises(ValidationError):
        ActionEconomyPlan(
            actor_id="actor",
            ruleset="5.5e",
            steps=[{"kind": "end-turn", "ruleset": "5e"}],
        )


def test_move_and_dc_bounds_are_closed():
    with pytest.raises(ValidationError):
        MoveStep(kind="move", distance_feet=301)
    with pytest.raises(ValidationError):
        ActionEconomyPlan(
            actor_id="actor",
            ruleset="5.5e",
            steps=[{"kind": "check", "ability": "wisdom", "dc": 31}],
        )
