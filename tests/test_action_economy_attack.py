import copy

import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy_service import ActionEconomyService
from app.services.action_economy_transitions import ActionEconomyError
from app.services.repos import SqliteSessionStore


def open_store():
    store = SqliteSessionStore(":memory:")
    character = Character(name="Hero", hp_current=20, hp_max=20)
    store.create_session(
        "s-1",
        character.model_dump(mode="json"),
    )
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
        hp_current=12,
        hp_max=12,
        character_link=False,
    )
    encounter = EncounterState(
        participants=[hero, goblin],
        active_participant_id="hero",
        ruleset="5.5e",
    )
    store.save_encounter("s-1", encounter.model_dump(mode="json"))
    return store


def attack_plan():
    return ActionEconomyPlan(
        actor_id="hero",
        ruleset="5.5e",
        steps=[{"kind": "action", "action_id": "attack"}],
    )


def test_deferred_attack_commits_economy_damage_and_audit_once():
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        before_encounter = copy.deepcopy(store.get_encounter("s-1"))
        result = service.commit_step(
            "s-1",
            attack_plan(),
            source="ToolService:/attack",
            pending_effect={
                "kind": "combat.damage",
                "amount": 6,
                "target_id": "goblin",
            },
        )
        assert result["encounter"]["actor_economies"]["hero"]["finite"]["action_remaining"] == 0
        assert result["encounter"]["participants"][1]["hp_current"] == 6
        audits = store.list_mutation_audit("s-1")
        assert len(audits) == 1
        assert audits[0]["source"] == "ToolService:/attack"
        assert store.get_encounter("s-1") != before_encounter
    finally:
        store.close()


@pytest.mark.parametrize("target_id", ["missing", "foreign"])
def test_stale_or_foreign_target_rejected_before_commit(target_id):
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        before_encounter = copy.deepcopy(store.get_encounter("s-1"))
        before_audits = copy.deepcopy(store.list_mutation_audit("s-1"))
        with pytest.raises(ActionEconomyError):
            service.commit_step(
                "s-1",
                attack_plan(),
                pending_effect={
                    "kind": "combat.damage",
                    "amount": 6,
                    "target_id": target_id,
                },
            )
        assert store.get_encounter("s-1") == before_encounter
        assert store.list_mutation_audit("s-1") == before_audits
    finally:
        store.close()


def test_exhausted_action_rejected_without_write():
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        service.commit_step("s-1", attack_plan(), source="ToolService:/attack")
        before = copy.deepcopy(store.get_encounter("s-1"))
        with pytest.raises(ActionEconomyError):
            service.commit_step(
                "s-1",
                attack_plan(),
                source="ToolService:/attack",
                pending_effect={
                    "kind": "combat.damage",
                    "amount": 6,
                    "target_id": "goblin",
                },
            )
        assert store.get_encounter("s-1") == before
        assert len(store.list_mutation_audit("s-1")) == 1
    finally:
        store.close()


def test_post_roll_commit_failure_changes_nothing_and_has_no_audit(monkeypatch):
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        before_encounter = copy.deepcopy(store.get_encounter("s-1"))
        before_character = copy.deepcopy(store.get_character("s-1"))

        def fail_commit(*args, **kwargs):
            raise RuntimeError("disk failure")

        monkeypatch.setattr(store, "commit_mutation", fail_commit)
        with pytest.raises(ActionEconomyError):
            service.commit_step(
                "s-1",
                attack_plan(),
                source="ToolService:/attack",
                pending_effect={
                    "kind": "combat.damage",
                    "amount": 6,
                    "target_id": "goblin",
                },
            )
        assert store.get_encounter("s-1") == before_encounter
        assert store.get_character("s-1") == before_character
        assert store.list_mutation_audit("s-1") == []
    finally:
        store.close()
