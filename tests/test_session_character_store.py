"""Session character storage on the store (SPEC-0013 WP-2, ADR-0008 D5)."""

import inspect
import json
import sqlite3

import pytest

from app.repos import SqliteSessionStore
from app.type_defs import SessionStore

ARIA = {
    "id": "hero-1",
    "identity": {"name": "Aria", "species_slug": "elf"},
    "progression": {"classes": [{"class_slug": "ranger", "level": 3}]},
    "hit_points": {"current": 24, "maximum": 28, "temporary": 0},
    "ac": 14,
    "abilities": {
        "strength": 12,
        "dexterity": 16,
        "constitution": 13,
        "intelligence": 11,
        "wisdom": 15,
        "charisma": 10,
    },
    "conditions": ["Blessed"],
}

V1_DDL = [
    "CREATE TABLE IF NOT EXISTS sessions (id TEXT PRIMARY KEY, created_at TEXT NOT NULL)",
    "CREATE TABLE IF NOT EXISTS messages ("
    "seq INTEGER PRIMARY KEY, "
    "session_id TEXT NOT NULL REFERENCES sessions(id), "
    "id TEXT NOT NULL, "
    "client_message_id TEXT, "
    "role TEXT, "
    "content TEXT, "
    "status TEXT NOT NULL, "
    "meta TEXT NOT NULL, "
    "created_at TEXT NOT NULL, "
    "updated_at TEXT NOT NULL, "
    "UNIQUE(session_id, id))",
    "CREATE INDEX IF NOT EXISTS idx_messages_client ON messages(session_id, client_message_id)",
]


def _make_v1_db(path) -> None:
    conn = sqlite3.connect(str(path))
    with conn:
        for ddl in V1_DDL:
            conn.execute(ddl)
        conn.execute(
            "INSERT INTO sessions (id, created_at) VALUES ('s-old', '2026-01-01T00:00:00')"
        )
        conn.execute("PRAGMA user_version = 1")
    conn.close()


def test_create_and_get_character_round_trip():
    store = SqliteSessionStore(":memory:")
    try:
        store.create_session("s", character=ARIA)
        stored = store.get_character("s")
        assert stored["identity"]["name"] == "Aria"
        assert stored["hit_points"]["current"] == 24
        assert stored["progression"]["classes"][0]["level"] == 3
        with store._db.read() as conn:
            legacy = conn.execute("SELECT character FROM sessions WHERE id = 's'").fetchone()[
                "character"
            ]
            link = conn.execute(
                "SELECT character_id FROM session_characters WHERE session_id = 's'"
            ).fetchone()
            canonical = conn.execute("SELECT data FROM characters WHERE id = 'hero-1'").fetchone()
        assert legacy is None
        assert link["character_id"] == "hero-1"
        assert json.loads(canonical["data"]) == stored
    finally:
        store.close()


def test_get_character_returns_fresh_dict():
    store = SqliteSessionStore(":memory:")
    store.create_session("s", character=ARIA)
    first = store.get_character("s")
    first["identity"]["name"] = "Mutated"
    first["abilities"]["strength"] = 1
    assert store.get_character("s")["identity"]["name"] == "Aria"
    assert store.get_character("s")["abilities"]["strength"] == 12


def test_session_without_character_reads_none():
    store = SqliteSessionStore(":memory:")
    try:
        store.create_session("s")
        assert store.get_character("s") is None
        assert store.get_session("s") == []
        with store._db.read() as conn:
            assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 0
            assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 0
    finally:
        store.close()


def test_get_character_uses_canonical_row_instead_of_legacy_session_value():
    store = SqliteSessionStore(":memory:")
    try:
        store.create_session("s", character=ARIA)
        with store._db.transaction() as conn:
            conn.execute(
                "UPDATE sessions SET character = ? WHERE id = 's'",
                (json.dumps({**ARIA, "identity": {"name": "Legacy"}}),),
            )
        assert store.get_character("s")["identity"]["name"] == "Aria"
    finally:
        store.close()


def test_reusing_character_id_replaces_one_canonical_row_for_new_session():
    store = SqliteSessionStore(":memory:")
    replacement = {
        **ARIA,
        "identity": {**ARIA["identity"], "name": "Aria the Ranger"},
    }
    try:
        store.create_session("s-1", character=ARIA)
        store.create_session("s-2", character=replacement)

        assert store.get_character("s-1")["identity"]["name"] == "Aria the Ranger"
        assert store.get_character("s-2")["identity"]["name"] == "Aria the Ranger"
        with store._db.read() as conn:
            assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 1
            assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 2
    finally:
        store.close()


def test_get_character_unknown_session_raises_key_error():
    store = SqliteSessionStore(":memory:")
    with pytest.raises(KeyError):
        store.get_character("nope")


def test_character_survives_reopen(tmp_path):
    path = tmp_path / "char.db"
    store = SqliteSessionStore(str(path))
    store.create_session("s", character=ARIA)
    store.close()

    reopened = SqliteSessionStore(str(path))
    try:
        stored = reopened.get_character("s")
        assert stored["identity"]["name"] == "Aria"
        assert stored["hit_points"]["current"] == 24
    finally:
        reopened.close()


def test_migrated_old_session_reads_none(tmp_path):
    path = tmp_path / "old.db"
    _make_v1_db(path)

    store = SqliteSessionStore(str(path))
    try:
        assert store.get_character("s-old") is None
    finally:
        store.close()


def test_character_is_immutable_for_session():
    store = SqliteSessionStore(":memory:")
    store.create_session("s", character=ARIA)
    assert not hasattr(store, "set_character")
    assert not hasattr(store, "update_character")

    with pytest.raises(sqlite3.IntegrityError):
        store.create_session(
            "s",
            character={
                **ARIA,
                "identity": {**ARIA["identity"], "name": "Other"},
            },
        )
    assert store.get_character("s")["identity"]["name"] == "Aria"


def test_duplicate_session_rolls_back_canonical_character_replacement():
    store = SqliteSessionStore(":memory:")
    try:
        store.create_session("s", character=ARIA)
        replacement = {**ARIA, "hit_points": {**ARIA["hit_points"], "current": 1}}
        with pytest.raises(sqlite3.IntegrityError):
            store.create_session("s", character=replacement)
        assert store.get_character("s")["hit_points"]["current"] == 24
        with store._db.read() as conn:
            assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 1
            assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 1
    finally:
        store.close()


def test_invalid_character_creation_leaves_no_session_character_or_link():
    store = SqliteSessionStore(":memory:")
    try:
        with pytest.raises(ValueError, match=".+"):
            store.create_session("s", character={**ARIA, "id": ""})
        with store._db.read() as conn:
            assert conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 0
            assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 0
            assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 0
    finally:
        store.close()


def test_character_link_sql_failure_rolls_back_session_and_character():
    store = SqliteSessionStore(":memory:")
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
            if "INSERT INTO session_characters" in sql:
                raise sqlite3.OperationalError("injected")
            return real_conn.execute(sql, params)

    store._db._conn = FailingConnection()
    try:
        with pytest.raises(sqlite3.OperationalError):
            store.create_session("s", character=ARIA)
    finally:
        store._db._conn = real_conn

    with store._db.read() as conn:
        assert conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 0
        assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 0
        assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 0
    store.close()


def test_signatures_match_spec():
    for owner in (SessionStore, SqliteSessionStore):
        sig = inspect.signature(owner.create_session)
        assert list(sig.parameters) == ["self", "session_id", "character", "campaign_setup"]
        assert sig.parameters["character"].default is None

        sig = inspect.signature(owner.get_character)
        assert list(sig.parameters) == ["self", "session_id"]


def _insert_canonical_character(store, character):
    now = "2026-12-12T12:00:00+00:00"
    with store._db.transaction() as conn:
        conn.execute(
            "INSERT INTO characters (id, data, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (character["id"], json.dumps(character), now, now),
        )


def test_t1_4_get_character_by_id_returns_fresh_validated_dict():
    store = SqliteSessionStore(":memory:")
    _insert_canonical_character(store, ARIA)

    first = store.get_character_by_id("hero-1")
    first["identity"]["name"] = "Mutated"
    first["abilities"]["strength"] = 1

    assert store.get_character_by_id("hero-1")["identity"]["name"] == "Aria"
    assert store.get_character_by_id("hero-1")["abilities"]["strength"] == 12
    assert "id" in store.get_character_by_id("hero-1")


def test_t1_4_list_characters_is_deterministic_and_fresh():
    store = SqliteSessionStore(":memory:")
    _insert_canonical_character(store, {**ARIA, "id": "hero-z"})
    _insert_canonical_character(store, {**ARIA, "id": "hero-a"})

    characters = store.list_characters()
    characters[0]["identity"]["name"] = "Mutated"

    assert [character["id"] for character in characters] == ["hero-a", "hero-z"]
    assert store.list_characters()[0]["identity"]["name"] == "Aria"


def test_t1_4_get_character_unknown_id_raises_key_error():
    store = SqliteSessionStore(":memory:")
    with pytest.raises(KeyError, match="missing"):
        store.get_character_by_id("missing")


def test_t1_4_repository_methods_are_on_protocol_and_store():
    assert list(inspect.signature(SessionStore.get_character_by_id).parameters) == [
        "self",
        "character_id",
    ]
    assert list(inspect.signature(SessionStore.list_characters).parameters) == ["self"]
    assert list(inspect.signature(SqliteSessionStore.get_character_by_id).parameters) == [
        "self",
        "character_id",
    ]
    assert list(inspect.signature(SqliteSessionStore.list_characters).parameters) == ["self"]
