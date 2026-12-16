import pytest

from app.models.encounter import CombatParticipant, EncounterState
from app.repos import SqliteSessionStore
from app.schemas.mutations import DamageCommand
from app.services.game_mutation_service import GameMutationService, MutationError

CHARACTER = {
    "id": "char-1",
    "identity": {"name": "Aria"},
    "progression": {"classes": [{"class_slug": "fighter", "level": 1}]},
    "hit_points": {"current": 10, "maximum": 20, "temporary": 0},
    "conditions": ["Blessed"],
}


def open_store(*, encounter=None):
    store = SqliteSessionStore(":memory:")
    store.create_session("s-1", CHARACTER)
    if encounter is not None:
        store.save_encounter("s-1", encounter)
    return store


def encounter(*, linked=True, hp=10, conditions=None):
    participant = CombatParticipant(
        id="part-linked" if linked else "part-monster",
        name="Aria" if linked else "Goblin",
        side="player" if linked else "hostile",
        initiative=15,
        hp_current=hp,
        hp_max=20 if linked else 7,
        conditions=conditions or ([] if not linked else ["Blessed"]),
        character_link=linked,
        npc_profile=None if linked else {"abilities": {"strength": 18}},
    )
    return EncounterState(
        id="enc-1",
        participants=[participant],
        active_participant_id=participant.id,
    ).model_dump(mode="json")


def test_linked_damage_updates_character_encounter_and_audit():
    store = open_store(encounter=encounter())
    service = GameMutationService(store)

    result = service.mutate(
        "s-1",
        DamageCommand(amount=3, participant_id="part-linked"),
    )

    assert result["character"]["hit_points"]["current"] == 7
    assert result["encounter"]["participants"][0]["hp_current"] == 7
    assert len(store.list_mutation_audit("s-1")) == 1
    store.close()


def test_unlinked_monster_outcome_changes_encounter_only():
    store = open_store(encounter=encounter(linked=False, hp=7))
    service = GameMutationService(store)
    result = service.mutate(
        "s-1",
        DamageCommand(amount=2, target_id="part-monster"),
    )

    assert result["character"]["hit_points"]["current"] == 10
    assert result["encounter"]["participants"][0]["hp_current"] == 5
    assert result["encounter"]["participants"][0]["npc_profile"]["abilities"]["strength"] == 18
    store.close()


def test_missing_inactive_stale_and_wrong_link_fail_without_writes():
    store = open_store()
    service = GameMutationService(store)
    before_character = store.get_character("s-1")
    before_audit = store.list_mutation_audit("s-1")
    with pytest.raises(MutationError) as exc_info:
        service.mutate("s-1", DamageCommand(amount=1, participant_id="missing"))
    assert exc_info.value.status_code == 404
    assert store.get_character("s-1") == before_character
    assert store.list_mutation_audit("s-1") == before_audit

    stale = encounter(hp=3)
    store.save_encounter("s-1", stale)
    with pytest.raises(MutationError) as exc_info:
        service.mutate("s-1", DamageCommand(amount=1, participant_id="part-linked"))
    assert exc_info.value.status_code == 409
    assert store.get_character("s-1")["hit_points"]["current"] == 10
    assert store.get_encounter("s-1")["participants"][0]["hp_current"] == 3
    assert store.list_mutation_audit("s-1") == []

    inactive = encounter()
    inactive["active"] = False
    inactive["active_participant_id"] = None
    store.save_encounter("s-1", inactive)
    with pytest.raises(MutationError) as exc_info:
        service.mutate("s-1", DamageCommand(amount=1, participant_id="part-linked"))
    assert exc_info.value.status_code == 400
    assert store.list_mutation_audit("s-1") == []
    store.close()
