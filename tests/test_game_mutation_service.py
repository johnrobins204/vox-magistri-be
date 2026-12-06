import pytest

from app.schemas.mutations import (
    AddConditionCommand,
    DamageCommand,
    HealCommand,
    LevelUpCommand,
    RemoveConditionCommand,
    TempHpCommand,
)
from app.services.game_mutation_service import (
    MUTATOR_REGISTRY,
    GameMutationService,
    MutationError,
)
from app.services.repos import SqliteSessionStore


def character():
    return {
        "id": "hero-1",
        "name": "Aria",
        "char_class": "fighter",
        "level": 1,
        "hp_current": 10,
        "hp_max": 20,
        "temp_hp": 2,
        "conditions": ["Blessed"],
    }


@pytest.fixture
def store():
    value = SqliteSessionStore(":memory:")
    value.create_session("s-1", character())
    yield value
    value.close()


def test_mutation_registry_is_exact_closed_union():
    assert set(MUTATOR_REGISTRY) == {
        "damage",
        "heal",
        "temp_hp",
        "condition_add",
        "condition_remove",
        "level_up",
    }


@pytest.mark.parametrize(
    ("command", "field", "expected"),
    [
        (DamageCommand(amount=5), "hp_current", 7),
        (HealCommand(amount=5), "hp_current", 15),
        (TempHpCommand(amount=9), "temp_hp", 9),
        (AddConditionCommand(condition="Prone"), "conditions", ["Blessed", "Prone"]),
        (RemoveConditionCommand(condition="blessed"), "conditions", []),
        (LevelUpCommand(class_slug="fighter"), "level", 2),
    ],
)
def test_mutation_dispatch_commits_once_and_audits(store, command, field, expected):
    service = GameMutationService(store)
    result = service.mutate("s-1", command)
    assert result["character"][field] == expected
    assert result["audit_id"]
    listed = store.list_mutation_audit("s-1")
    assert len(listed) == 1
    assert listed[0]["command"] == command.kind
    assert listed[0]["target_id"] == "hero-1"


def test_authorization_and_target_errors_are_stable(store):
    service = GameMutationService(store)
    with pytest.raises(MutationError) as missing_session:
        service.mutate("missing", DamageCommand(amount=1))
    assert missing_session.value.status_code == 404

    store._conn.execute("UPDATE sessions SET character = NULL WHERE id = 's-1'")
    store._conn.commit()
    with pytest.raises(MutationError) as missing_character:
        service.mutate("s-1", DamageCommand(amount=1))
    assert missing_character.value.status_code == 404


def test_tool_source_is_a_fixed_approved_audit_source(store):
    service = GameMutationService(store)
    result = service.mutate(
        "s-1",
        DamageCommand(amount=1),
        source="ToolService:/attack",
    )
    audit = store.list_mutation_audit("s-1")[0]
    assert result["audit_id"] == audit["id"]
    assert audit["source"] == "ToolService:/attack"

    with pytest.raises(MutationError, match="Audit source is unregistered"):
        service.mutate(
            "s-1",
            DamageCommand(amount=1),
            source="client-selected",
        )


def test_prepare_is_copy_only_and_mutate_commits_prepared_outcome_once(store):
    service = GameMutationService(store)
    prepared = service.prepare("s-1", DamageCommand(amount=3))

    assert prepared["character"]["hp_current"] == 9
    assert store.get_character("s-1")["hp_current"] == 10
    assert store.list_mutation_audit("s-1") == []

    result = service.mutate("s-1", DamageCommand(amount=3))
    assert result["character"]["hp_current"] == 9
    assert len(store.list_mutation_audit("s-1")) == 1
