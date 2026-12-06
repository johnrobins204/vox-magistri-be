import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy_service import ActionEconomyService
from app.services.action_economy_transitions import ActionEconomyError
from app.services.repos import SqliteSessionStore


def open_store():
    store = SqliteSessionStore(":memory:")
    store.create_session(
        "s-1",
        Character(name="Hero", hp_current=20, hp_max=20).model_dump(mode="json"),
    )
    participant = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=20,
        hp_max=20,
        character_link=True,
    )
    encounter = EncounterState(
        participants=[participant],
        active_participant_id="hero",
        ruleset="5.5e",
    )
    store.save_encounter("s-1", encounter.model_dump(mode="json"))
    return store


def test_commit_step_commits_economy_and_audit_once():
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        plan = ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "move", "distance_feet": 10}],
        )
        result = service.commit_step("s-1", plan)
        assert result["encounter"]["actor_economies"]["hero"]["movement"]["walk_remaining"] == 20
        assert len(store.list_mutation_audit("s-1")) == 1
    finally:
        store.close()


def test_failed_or_repeated_step_cannot_spend_twice():
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        plan = ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        service.commit_step("s-1", plan)
        before = store.get_encounter("s-1")
        with pytest.raises(ActionEconomyError):
            service.commit_step("s-1", plan)
        assert store.get_encounter("s-1") == before
        assert len(store.list_mutation_audit("s-1")) == 1
    finally:
        store.close()
