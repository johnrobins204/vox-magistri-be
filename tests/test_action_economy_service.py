import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.type_defs import ActionEconomyProtocol


def test_action_economy_service_satisfies_workflow_protocol():
    assert isinstance(ActionEconomyService(), ActionEconomyProtocol)


def test_action_economy_service_has_one_store_constructor_shape():
    with pytest.raises(TypeError, match="session_store"):
        ActionEconomyService(session_store=object())


def test_prepare_plan_is_copied_and_resolves_no_rng_or_writes():
    encounter = EncounterState.model_validate(
        {
            "id": "e-1",
            "ruleset": "5.5e",
            "active": True,
            "round": 1,
            "active_participant_id": "hero",
            "participants": [
                CombatParticipant(
                    id="hero",
                    name="Hero",
                    side="player",
                    initiative=20,
                    hp_current=10,
                    hp_max=10,
                    character_link=True,
                ).model_dump(mode="json")
            ],
        }
    )
    plan = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[
            {"kind": "move", "distance_feet": 5},
            {"kind": "action", "action_id": "attack"},
        ],
    )
    before = encounter.model_dump(mode="json")

    prepared = ActionEconomyService().prepare_plan(
        plan,
        encounter,
        character=Character(identity={"name": "Hero"}),
    )

    assert encounter.model_dump(mode="json") == before
    assert [step.kind for step in prepared.resolved_steps] == ["move", "action"]


def test_prepare_plan_static_failure_is_found_before_dynamic_resolution(monkeypatch):
    encounter = EncounterState.model_validate(
        {
            "id": "e-1",
            "ruleset": "5.5e",
            "active": True,
            "round": 1,
            "active_participant_id": "hero",
            "participants": [
                CombatParticipant(
                    id="hero",
                    name="Hero",
                    side="player",
                    initiative=20,
                    hp_current=10,
                    hp_max=10,
                    npc_profile={},
                ).model_dump(mode="json")
            ],
        }
    )
    plan = ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[
            {"kind": "move", "distance_feet": 100},
            {"kind": "check", "ability": "strength", "dc": 10},
        ],
    )

    class ForbiddenRng:
        def randint(self, *args):
            raise AssertionError("RNG ran during static preparation")

    with pytest.raises(ActionEconomyError, match="movement budget exceeded"):
        ActionEconomyService().prepare_plan(plan, encounter, rng=ForbiddenRng())
