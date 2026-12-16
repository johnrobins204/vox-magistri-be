import sqlite3

import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.repos import SqliteSessionStore


def character():
    return Character.model_validate(
        {
            "id": "char-1",
            "identity": {"name": "Aria"},
            "hit_points": {
                "current": 10,
                "maximum": 20,
                "temporary": 2,
            },
            "conditions": ["Blessed"],
        }
    ).model_dump(mode="json")


def character_with_hp(current: int) -> dict:
    value = character()
    value["hit_points"]["current"] = current
    return value


def encounter():
    participant = CombatParticipant.model_validate(
        {
            "id": "part-1",
            "name": "Aria",
            "side": "player",
            "initiative": 15,
            "hp_current": 10,
            "hp_max": 20,
            "character_link": True,
        }
    )
    return EncounterState.model_validate(
        {
            "id": "enc-1",
            "active": True,
            "round": 2,
            "active_participant_id": "part-1",
            "participants": [participant],
        }
    ).model_dump(mode="json")


def open_store():
    store = SqliteSessionStore(":memory:")
    store.create_session("s-1", character())
    return store


def audit(**changes):
    value = {
        "source": "rest",
        "command": "damage",
        "target_type": "character",
        "target_id": "char-1",
        "outcome": "success",
        "reason": "damage applied",
    }
    value.update(changes)
    return value


def test_mutation_state_and_audit_commit_one_transaction_and_return_copies():
    store = open_store()
    try:
        changed = character_with_hp(7)
        result = store.commit_mutation(
            "s-1", character=changed, encounter=encounter(), audit=audit()
        )
        changed["hit_points"]["current"] = 1

        assert result["character"]["hit_points"]["current"] == 7
        assert result["encounter"]["id"] == "enc-1"
        assert store.get_character("s-1")["hit_points"]["current"] == 7
        assert store.get_encounter("s-1")["id"] == "enc-1"
        with store._db.read() as conn:
            session_character = conn.execute(
                "SELECT character FROM sessions WHERE id = 's-1'"
            ).fetchone()["character"]
            canonical = conn.execute(
                "SELECT data, updated_at FROM characters WHERE id = 'char-1'"
            ).fetchone()
        assert session_character is None
        assert canonical["data"]
        assert canonical["updated_at"]

        result["character"]["hit_points"]["current"] = 99
        listed = store.list_mutation_audit("s-1")
        assert store.get_character("s-1")["hit_points"]["current"] == 7
        assert len(listed) == 1
        assert listed[0]["session_id"] == "s-1"
        assert listed[0]["target_id"] == "char-1"
        assert listed[0]["outcome"] == "success"
    finally:
        store.close()


def test_mutation_store_uses_canonical_commit_and_audit_read_surface():
    store = open_store()
    try:
        assert callable(store.commit_mutation)
        assert callable(store.save_mutation_result)
        assert callable(store.list_mutation_audit)
        assert not hasattr(store, "list_mutation_audits")
    finally:
        store.close()


@pytest.mark.parametrize(
    ("character_value", "encounter_value"),
    [
        ({"not": "a character"}, None),
        (character(), {"not": "an encounter"}),
        (dict(character(), id="foreign-character"), encounter()),
    ],
)
def test_invalid_or_foreign_mutation_rolls_back(character_value, encounter_value):
    store = open_store()
    before_character = store.get_character("s-1")
    before_encounter = store.get_encounter("s-1")
    try:
        with pytest.raises((ValueError, KeyError)):
            store.commit_mutation(
                "s-1",
                character=character_value,
                encounter=encounter_value,
                audit=audit(),
            )
        assert store.get_character("s-1") == before_character
        assert store.get_encounter("s-1") == before_encounter
        assert store.list_mutation_audit("s-1") == []
    finally:
        store.close()


def test_foreign_session_and_target_and_sqlite_error_roll_back():
    store = open_store()
    store.create_session("s-2", character())
    try:
        with pytest.raises(KeyError):
            store.commit_mutation("missing", character=character(), audit=audit())
        with pytest.raises(ValueError, match=".+"):
            store.commit_mutation(
                "s-1",
                character=character(),
                audit=audit(target_id="not-char-1"),
            )

        real_conn = store._db.conn

        class FailingConnection:
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, traceback):
                if exc_type is not None:
                    real_conn.rollback()
                    return False
                real_conn.commit()
                return False

            def execute(self, sql, params=()):
                if "INSERT INTO mutation_audit" in sql:
                    raise sqlite3.OperationalError("injected")
                return real_conn.execute(sql, params)

        store._db._conn = FailingConnection()
        try:
            with pytest.raises(sqlite3.OperationalError):
                store.commit_mutation("s-1", character=character_with_hp(1), audit=audit())
        finally:
            store._db._conn = real_conn

        assert store.get_character("s-1")["hit_points"]["current"] == 10
        assert store.list_mutation_audit("s-1") == []
    finally:
        store.close()


def test_character_mutation_requires_existing_link_and_updates_canonical_timestamp():
    store = SqliteSessionStore(":memory:")
    store.create_session("bare")
    store.create_session("linked", character())
    with store._db.read() as conn:
        before = conn.execute("SELECT updated_at FROM characters WHERE id = 'char-1'").fetchone()[
            "updated_at"
        ]
    try:
        with pytest.raises(ValueError, match="linked session character"):
            store.commit_mutation("bare", character=character_with_hp(3), audit=audit())
        with pytest.raises(ValueError, match="does not belong"):
            store.commit_mutation(
                "linked",
                character=dict(character_with_hp(3), id="other"),
                audit=audit(),
            )
        store.commit_mutation("linked", character=character_with_hp(3), audit=audit())
        with store._db.read() as conn:
            after = conn.execute(
                "SELECT updated_at FROM characters WHERE id = 'char-1'"
            ).fetchone()["updated_at"]
        assert after >= before
        assert store.get_character("linked")["hit_points"]["current"] == 3
        assert store.list_mutation_audit("linked") != []
    finally:
        store.close()


def test_audit_is_closed_bounded_and_contains_no_privacy_fields():
    store = open_store()
    try:
        with pytest.raises(ValueError, match=".+"):
            store.commit_mutation(
                "s-1",
                character=character(),
                audit={**audit(), "prompt": "secret user prompt", "bearer": "secret-token"},
            )
        with pytest.raises(ValueError, match=".+"):
            store.commit_mutation(
                "s-1",
                character=character(),
                audit=audit(reason="x" * 501),
            )

        listed = store.list_mutation_audit("s-1")
        assert listed == []
    finally:
        store.close()


def test_turn_commit_replay_and_mutation_store_atomic_rollback():
    store = open_store()
    store.start_turn_draft(
        "s-1",
        {
            "draft_id": "d-1",
            "session_id": "s-1",
            "revision": 1,
            "lifecycle": "active",
            "prompt": "commit",
            "plan": {"actor_id": "char-1", "steps": []},
        },
    )
    try:
        store.commit_turn(
            "s-1",
            draft_id="d-1",
            revision=1,
            identity="turn-1",
            turn={"narration": "first"},
            character=character_with_hp(4),
            audit=audit(),
        )
        replay = store.commit_turn(
            "s-1",
            draft_id="d-1",
            revision=1,
            identity="turn-1",
            turn={"narration": "replacement"},
            character=character_with_hp(1),
            audit=audit(),
        )
        assert replay["turn"] == {"narration": "first"}
        assert store.get_character("s-1")["hit_points"]["current"] == 4
        assert len(store.list_committed_turns("s-1")) == 1
        assert len(store.list_mutation_audit("s-1")) == 1
    finally:
        store.close()
