import pytest

from app.repos import SqliteSessionStore
from app.schemas.mutations import (
    AddConditionCommand,
    DamageCommand,
    HealCommand,
    LevelUpCommand,
    RemoveConditionCommand,
    TempHpCommand,
)
from app.services import game_mutation_service
from app.services.game_mutation_service import (
    TYPE_REGISTRY,
    GameMutationService,
    MutationError,
)


def character():
    return {
        "id": "hero-1",
        "identity": {"name": "Aria"},
        "progression": {"classes": [{"class_slug": "fighter", "level": 1}]},
        "hit_points": {"current": 10, "maximum": 20, "temporary": 2},
        "conditions": ["Blessed"],
    }


@pytest.fixture
def store():
    value = SqliteSessionStore(":memory:")
    value.create_session("s-1", character())
    yield value
    value.close()


def test_mutation_registry_is_exact_closed_union():
    assert set(TYPE_REGISTRY) == {
        DamageCommand,
        HealCommand,
        TempHpCommand,
        AddConditionCommand,
        RemoveConditionCommand,
        LevelUpCommand,
    }


@pytest.mark.parametrize(
    ("command", "path", "expected"),
    [
        (DamageCommand(amount=5), ("hit_points", "current"), 7),
        (HealCommand(amount=5), ("hit_points", "current"), 15),
        (TempHpCommand(amount=9), ("hit_points", "temporary"), 9),
        (AddConditionCommand(condition="Prone"), ("conditions",), ["Blessed", "Prone"]),
        (RemoveConditionCommand(condition="blessed"), ("conditions",), []),
        (LevelUpCommand(class_slug="fighter"), ("progression", "total_level"), 2),
    ],
)
def test_mutation_dispatch_commits_once_and_audits(store, command, path, expected):
    service = GameMutationService(store)
    result = service.mutate("s-1", command)
    actual = result["character"]
    if path == ("progression", "total_level"):
        actual = sum(item["level"] for item in actual["progression"]["classes"])
    else:
        for key in path:
            actual = actual[key]
    assert actual == expected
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

    with store._db.transaction() as conn:
        conn.execute("DELETE FROM session_characters WHERE session_id = 's-1'")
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

    assert prepared["character"]["hit_points"]["current"] == 9
    assert store.get_character("s-1")["hit_points"]["current"] == 10
    assert store.list_mutation_audit("s-1") == []

    result = service.mutate("s-1", DamageCommand(amount=3))
    assert result["character"]["hit_points"]["current"] == 9
    assert len(store.list_mutation_audit("s-1")) == 1


def test_list_audit_uses_the_committed_read_surface_and_maps_failures(store, monkeypatch):
    service = GameMutationService(store)
    committed = service.mutate("s-1", DamageCommand(amount=1))

    assert service.list_audit("s-1") == store.list_mutation_audit("s-1")
    assert service.list_audit("s-1")[0]["id"] == committed["audit_id"]

    with pytest.raises(MutationError) as missing:
        service.list_audit("missing")
    assert (missing.value.status_code, missing.value.detail) == (404, "Session not found")

    with pytest.raises(MutationError) as invalid:
        service.list_audit("s-1", limit=0)
    assert (invalid.value.status_code, invalid.value.detail) == (
        409,
        "Invalid mutation audit request",
    )

    def unreadable(*_args, **_kwargs):
        raise OSError("database unavailable")

    monkeypatch.setattr(store, "list_mutation_audit", unreadable)
    with pytest.raises(MutationError) as unavailable:
        service.list_audit("s-1")
    assert (unavailable.value.status_code, unavailable.value.detail) == (
        500,
        "Mutation audit could not be read",
    )


def test_mutate_maps_commit_io_failure_without_reclassifying_programmer_errors(store, monkeypatch):
    service = GameMutationService(store)
    before = store.get_character("s-1")

    def unavailable(*_args, **_kwargs):
        raise OSError("database unavailable")

    monkeypatch.setattr(store, "commit_mutation", unavailable)
    with pytest.raises(MutationError) as unavailable_error:
        service.mutate("s-1", DamageCommand(amount=1))

    assert (unavailable_error.value.status_code, unavailable_error.value.detail) == (
        500,
        "Mutation could not be committed",
    )
    assert store.get_character("s-1") == before
    assert store.list_mutation_audit("s-1") == []


def test_mutate_does_not_reclassify_unexpected_programmer_errors(store, monkeypatch):
    service = GameMutationService(store)

    def broken_commit(*args, **kwargs):
        raise RuntimeError("programmer bug")

    monkeypatch.setattr(store, "commit_mutation", broken_commit)
    with pytest.raises(RuntimeError, match="programmer bug"):
        service.mutate("s-1", DamageCommand(amount=1))


def test_canonical_mutation_surface_only(store):
    service = GameMutationService(store)
    assert hasattr(service, "mutate")
    assert hasattr(service, "prepare")
    assert hasattr(service, "list_audit")

    for name in (
        "apply",
        "execute",
        "apply_mutation",
        "execute_mutation",
        "mutate_character",
        "list_mutation_audit",
    ):
        assert not hasattr(service, name)

    for name in (
        "MUTATOR_REGISTRY",
        "TYPED_MUTATOR_REGISTRY",
        "CHARACTER_MUTATOR_REGISTRY",
        "REGISTRY",
    ):
        assert not hasattr(game_mutation_service, name)
