from copy import deepcopy

import pytest

from app.models.encounter import CombatParticipant, EncounterState
from app.reference.action_economy import ActionEconomyIndex, load_action_economy
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_service import (
    ActionEconomyError,
    ActionEconomyService,
)


@pytest.fixture
def economy():
    return ActionEconomyService(ActionEconomyIndex(load_action_economy()))


@pytest.fixture
def encounter():
    active = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=20,
        hp_max=20,
        npc_profile={},
    )
    other = CombatParticipant(
        id="goblin",
        name="Goblin",
        side="hostile",
        initiative=10,
        hp_current=7,
        hp_max=7,
        npc_profile={},
    )
    encounter = EncounterState(
        participants=[active, other],
        active_participant_id="hero",
        ruleset="5.5e",
    )
    encounter.actor_economies["hero"].movement.walk_remaining = 30
    encounter.actor_economies["goblin"].movement.walk_remaining = 30
    return encounter


def test_preview_is_ordered_server_costed_and_copied(economy, encounter):
    original = encounter.model_dump(mode="json")
    plan = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[
            {"kind": "move", "distance_feet": 15},
            {"kind": "action", "action_id": "attack"},
            {"kind": "bonus", "action_id": "offhand-attack"},
            {"kind": "end-turn"},
        ],
    )

    result = economy.preview(plan, encounter)

    assert [step.definition_id for step in result.resolved_steps] == [
        "move",
        "attack",
        "offhand-attack",
        "end-turn",
    ]
    assert [effect.kind for step in result.resolved_steps for effect in step.compound_effects] == [
        "move",
        "attack-roll",
        "damage",
        "attack-roll",
        "damage",
        "end-turn",
    ]
    assert result.encounter.actor_economies["hero"].movement.walk_remaining == 15
    assert result.encounter.actor_economies["hero"].finite.action_remaining == 0
    assert result.encounter.actor_economies["hero"].finite.bonus_remaining == 0
    assert encounter.model_dump(mode="json") == original
    result.encounter.actor_economies["hero"].movement.walk_remaining = 0
    assert encounter.actor_economies["hero"].movement.walk_remaining == 30


def test_budget_actor_ruleset_and_overrun_reject_before_output(economy, encounter):
    for plan in (
        ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "move", "distance_feet": 31}],
        ),
        ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[
                {"kind": "action", "action_id": "attack"},
                {"kind": "action", "action_id": "dash"},
            ],
        ),
        ActionEconomyPlan(
            actor_id="goblin",
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        ),
        ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "move", "distance_feet": 300}],
        ),
    ):
        with pytest.raises(ActionEconomyError):
            economy.preview(plan, encounter)

    wrong_ruleset = encounter.model_copy(deep=True)
    wrong_ruleset.ruleset = "5.5e"
    plan = ActionEconomyPlan(
        actor_id="hero", ruleset="5.5e", steps=[{"kind": "move", "distance_feet": 5}]
    )
    assert economy.preview(plan, wrong_ruleset)


def test_compound_subeffects_are_fixed_server_order(economy, encounter):
    plan = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[{"kind": "action", "action_id": "attack"}],
    )
    result = economy.preview(plan, encounter)
    assert [effect.order for effect in result.resolved_steps[0].compound_effects] == [1, 2]
    assert result.resolved_steps[0].compound_effects[0].kind == "attack-roll"


def test_reaction_is_once_per_actor_and_only_off_turn(economy, encounter):
    plan = ActionEconomyPlan(
        actor_id="goblin",
        ruleset="5.5e",
        steps=[{"kind": "reaction", "action_id": "opportunity-attack"}],
    )
    first = economy.preview(plan, encounter)
    assert first.encounter.actor_economies["goblin"].finite.reaction_remaining == 0

    with pytest.raises(ActionEconomyError):
        economy.preview(plan, first.encounter)

    other = deepcopy(encounter)
    other.actor_economies["hero"].finite.reaction_remaining = 1
    with pytest.raises(ActionEconomyError):
        economy.preview(
            ActionEconomyPlan(
                actor_id="hero",
                ruleset="5.5e",
                steps=[{"kind": "reaction", "action_id": "opportunity-attack"}],
            ),
            other,
        )


def test_end_turn_last_and_unknown_or_missing_definition_fail_closed(economy, encounter):
    plan = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[{"kind": "end-turn"}],
    )
    assert economy.preview(plan, encounter).resolved_steps[0].definition_id == "end-turn"

    bad = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[{"kind": "action", "action_id": "not-defined"}],
    )
    with pytest.raises(ActionEconomyError):
        economy.preview(bad, encounter)

    end_not_last = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[
            {"kind": "end-turn"},
            {"kind": "move", "distance_feet": 5},
        ],
    )
    with pytest.raises(ActionEconomyError):
        economy.preview(end_not_last, encounter)


def test_pure_executor_keeps_step_transition_order_without_mutating_input(encounter):
    from app.services.action_economy.action_economy_executor import execute_plan

    before = encounter.model_dump(mode="json")
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[
            {"kind": "move", "distance_feet": 5},
            {"kind": "bonus", "action_id": "offhand-attack"},
        ],
    )

    result = execute_plan(plan, encounter, finalize_end_turn=False)

    assert result.encounter.actor_economies["hero"].movement.walk_remaining == 25
    assert result.encounter.actor_economies["hero"].finite.bonus_remaining == 0
    assert encounter.model_dump(mode="json") == before
