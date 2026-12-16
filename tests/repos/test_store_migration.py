"""SqliteSessionStore migration ladder (SPEC-0013 WP-1; T-01..T-06; PAT-ARCH-008).

Old-version DBs are built with raw sqlite3 in tmp_path. Every store is closed.
"""

import json
import logging
import sqlite3
from contextlib import closing
from json import JSONDecodeError

import pytest
from pydantic import ValidationError

import app.repos.db as db_module
from app.repos import SqliteSessionStore
from app.repos.db import SqliteDatabase

LOGGER_NAME = "app.repos.db"

# Literal v1 base schema, as shipped before the ladder existed.
V1_SCHEMA = (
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
)


def _make_v1_db(path, extra_statements=()):
    with closing(sqlite3.connect(path)) as conn:
        with conn:
            for stmt in V1_SCHEMA:
                conn.execute(stmt)
            for stmt in extra_statements:
                conn.execute(stmt)
            conn.execute(
                "INSERT INTO sessions (id, created_at) "
                "VALUES ('s-old', '2026-01-01T00:00:00+00:00')"
            )
            conn.execute(
                "INSERT INTO messages (session_id, id, client_message_id, role, content, "
                "status, meta, created_at, updated_at) VALUES ('s-old', 'm-old', 'cm-old', "
                "'user', 'hello old', 'done', '{}', '2026-01-01T00:00:01+00:00', "
                "'2026-01-01T00:00:01+00:00')"
            )
        conn.execute("PRAGMA user_version = 1")


def _make_v2_db(path, extra_statements=()):
    _make_v1_db(
        path, extra_statements=("ALTER TABLE sessions ADD COLUMN character TEXT", *extra_statements)
    )
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 2")


WORLD_ENTITIES_DDL = (
    "CREATE TABLE IF NOT EXISTS world_entities (id TEXT PRIMARY KEY, session_id TEXT REFERENCES "
    "sessions(id), kind TEXT NOT NULL, name TEXT NOT NULL, aliases TEXT NOT NULL DEFAULT '[]', "
    "notes TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'canon', created_at TEXT NOT "
    "NULL, updated_at TEXT NOT NULL)"
)

LEGACY_CHARACTER = {
    "id": "hero-legacy",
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


def _raw_version(path):
    with closing(sqlite3.connect(path)) as conn:
        return conn.execute("PRAGMA user_version").fetchone()[0]


def _make_v3_db(path, extra_statements=()):
    _make_v2_db(path, extra_statements=(WORLD_ENTITIES_DDL, *extra_statements))
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 3")


def _make_v4_db(path, extra_statements=()):
    _make_v3_db(
        path,
        extra_statements=(
            "ALTER TABLE messages ADD COLUMN canon INTEGER DEFAULT 1",
            *extra_statements,
        ),
    )
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 4")


def _make_v5_db(path, extra_statements=()):
    _make_v4_db(
        path,
        extra_statements=(
            "ALTER TABLE world_entities ADD COLUMN evidence TEXT",
            *extra_statements,
        ),
    )
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 5")


def _make_v6_db(path, extra_statements=()):
    _make_v5_db(
        path,
        extra_statements=(
            "ALTER TABLE sessions ADD COLUMN encounter TEXT",
            *extra_statements,
        ),
    )
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 6")


def _make_v7_db(path, extra_statements=()):
    campaign_notes_ddl = (
        "CREATE TABLE IF NOT EXISTS campaign_notes ("
        "id TEXT PRIMARY KEY, session_id TEXT NOT NULL REFERENCES sessions(id), "
        "title TEXT NOT NULL, content TEXT NOT NULL, created_at TEXT NOT NULL, "
        "updated_at TEXT NOT NULL)"
    )
    _make_v6_db(path, extra_statements=(campaign_notes_ddl, *extra_statements))
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 7")


def _make_v8_db(path, extra_statements=()):
    mutation_audit_ddl = (
        "CREATE TABLE IF NOT EXISTS mutation_audit ("
        "id TEXT PRIMARY KEY, timestamp TEXT NOT NULL, source TEXT NOT NULL, "
        "command TEXT NOT NULL, session_id TEXT NOT NULL REFERENCES sessions(id), "
        "target_type TEXT NOT NULL, target_id TEXT NOT NULL, outcome TEXT NOT NULL, "
        "reason TEXT NOT NULL)"
    )
    _make_v7_db(path, extra_statements=(mutation_audit_ddl, *extra_statements))
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 8")


def _make_v13_character_db(path, characters=()):
    _make_v8_db(path)
    with closing(sqlite3.connect(path)) as conn, conn:
        for version, _table, _column, ddl in db_module._MIGRATIONS:
            if 9 <= version <= 13:
                conn.execute(ddl)
        for sequence, (session_id, raw_character) in enumerate(characters, start=1):
            if sequence > 1:
                conn.execute(
                    "INSERT INTO sessions (id, created_at) VALUES (?, ?)",
                    (session_id, f"2026-01-0{sequence}T00:00:00+00:00"),
                )
            conn.execute(
                "UPDATE sessions SET character = ? WHERE id = ?",
                (raw_character, session_id),
            )
        conn.execute("PRAGMA user_version = 13")


def _raw_version(path):
    with closing(sqlite3.connect(path)) as conn:
        return conn.execute("PRAGMA user_version").fetchone()[0]


def _raw_columns(path, table):
    with closing(sqlite3.connect(path)) as conn:
        return [row[1] for row in conn.execute(f"PRAGMA table_info({table})")]


def _migrated_records(caplog):
    return [r for r in caplog.records if r.getMessage() == "store.migrated"]


def test_t01_v1_file_db_keeps_rows_and_gains_character_column(tmp_path, caplog):
    path = str(tmp_path / "old.db")
    _make_v1_db(path)

    with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
        caplog.clear()
        database = SqliteDatabase(path)
    try:
        with database.read() as conn:
            assert conn.execute("SELECT id FROM messages").fetchall()[0]["id"] == "m-old"
    finally:
        database.close()

    assert "character" in _raw_columns(path, "sessions")
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT character FROM sessions WHERE id='s-old'").fetchone() == (None,)
    assert _raw_version(path) == 15

    records = _migrated_records(caplog)
    assert len(records) == 1
    assert records[0].levelno == logging.INFO
    assert records[0].__dict__["from"] == 1
    assert records[0].to == 15


def test_t02_reopen_migrated_file_is_a_noop(tmp_path, caplog):
    path = str(tmp_path / "old.db")
    _make_v1_db(path)
    SqliteDatabase(path).close()

    with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
        caplog.clear()
        database = SqliteDatabase(path)
    try:
        with database.read() as conn:
            assert conn.execute("SELECT id FROM messages").fetchall()[0]["id"] == "m-old"
    finally:
        database.close()

    assert _raw_version(path) == 15
    assert _migrated_records(caplog) == []


def test_t1_1_fresh_schema_is_foreign_key_enforced_and_reopen_is_noop(tmp_path):
    path = str(tmp_path / "characters.db")
    database = SqliteDatabase(path)
    try:
        with database.read() as conn:
            character_columns = [
                row[1] for row in conn.execute("PRAGMA table_info(characters)").fetchall()
            ]
            link_columns = [
                row[1] for row in conn.execute("PRAGMA table_info(session_characters)").fetchall()
            ]
            assert conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        with pytest.raises(sqlite3.IntegrityError), database.transaction() as conn:
            conn.execute(
                "INSERT INTO session_characters (session_id, character_id) VALUES (?, ?)",
                ("missing-session", "missing-character"),
            )
    finally:
        database.close()

    assert character_columns == ["id", "data", "created_at", "updated_at"]
    assert link_columns == ["session_id", "character_id"]
    assert _raw_version(path) == 15

    reopened = SqliteDatabase(path)
    reopened.close()
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT COUNT(*) FROM characters").fetchone() == (0,)
        assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone() == (0,)


def test_t1_2_v13_backfills_validated_character_and_preserves_legacy_data(tmp_path):
    path = str(tmp_path / "v13.db")
    legacy_json = json.dumps(LEGACY_CHARACTER)
    _make_v13_character_db(path, [("s-old", legacy_json)])

    store = SqliteSessionStore(path)
    try:
        assert [message["id"] for message in store.list_messages("s-old")] == ["m-old"]
        character = store.get_character_by_id("hero-legacy")
        with store._db.read() as conn:
            links = conn.execute(
                "SELECT session_id, character_id FROM session_characters"
            ).fetchall()
            preserved = conn.execute(
                "SELECT character FROM sessions WHERE id = 's-old'"
            ).fetchone()[0]
    finally:
        store.close()

    assert character["id"] == "hero-legacy"
    assert character["identity"]["name"] == "Aria"
    assert [tuple(row) for row in links] == [("s-old", "hero-legacy")]
    assert preserved == legacy_json
    assert "character" in _raw_columns(path, "sessions")
    assert _raw_version(path) == 15


def test_t1_2_reopen_does_not_repeat_backfill(tmp_path):
    path = str(tmp_path / "v13.db")
    _make_v13_character_db(path, [("s-old", json.dumps(LEGACY_CHARACTER))])
    SqliteSessionStore(path).close()

    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute("UPDATE sessions SET character = ? WHERE id = 's-old'", ("{bad",))

    reopened = SqliteSessionStore(path)
    try:
        assert reopened.get_character_by_id("hero-legacy")["id"] == "hero-legacy"
    finally:
        reopened.close()
    assert _raw_version(path) == 15


def test_t1_3_equal_duplicate_character_id_reuses_one_canonical_row(tmp_path):
    path = str(tmp_path / "duplicates.db")
    _make_v13_character_db(
        path,
        [
            ("s-old", json.dumps(LEGACY_CHARACTER)),
            ("s-duplicate", json.dumps(LEGACY_CHARACTER, indent=2)),
        ],
    )

    store = SqliteSessionStore(path)
    try:
        with store._db.read() as conn:
            character_count = conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0]
            links = conn.execute(
                "SELECT session_id, character_id FROM session_characters ORDER BY session_id"
            ).fetchall()
    finally:
        store.close()

    assert character_count == 1
    assert [tuple(row) for row in links] == [
        ("s-duplicate", "hero-legacy"),
        ("s-old", "hero-legacy"),
    ]


@pytest.mark.parametrize(
    ("second_payload", "error"),
    [
        (
            json.dumps(
                {
                    **LEGACY_CHARACTER,
                    "identity": {**LEGACY_CHARACTER["identity"], "name": "Not Aria"},
                }
            ),
            ValueError,
        ),
        ("{not-json", JSONDecodeError),
        (json.dumps({"id": "hero-legacy", "ac": 31}), ValidationError),
    ],
    ids=["unequal-id", "malformed-json", "invalid-character"],
)
def test_t1_3_invalid_backfill_rolls_back_without_advancing_version(
    tmp_path, second_payload, error
):
    path = str(tmp_path / "invalid.db")
    _make_v13_character_db(
        path,
        [
            ("s-old", json.dumps(LEGACY_CHARACTER)),
            ("s-invalid", second_payload),
        ],
    )

    with pytest.raises(error):
        SqliteSessionStore(path)

    assert _raw_version(path) == 14
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT COUNT(*) FROM characters").fetchone() == (0,)
        assert (
            conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'session_characters'"
            ).fetchone()
            is None
        )


def test_fresh_store_has_turn_draft_and_committed_turn_storage():
    database = SqliteDatabase(":memory:")
    try:
        session_columns = [row[1] for row in database.conn.execute("PRAGMA table_info(sessions)")]
        turn_columns = [
            row[1] for row in database.conn.execute("PRAGMA table_info(committed_turns)")
        ]
        version = database.conn.execute("PRAGMA user_version").fetchone()[0]
    finally:
        database.close()

    assert "turn_draft" in session_columns
    assert "id" in turn_columns
    assert "identity" in turn_columns
    assert version == 15


def test_t03_fresh_file_db_reaches_version_2(tmp_path, caplog):
    path = str(tmp_path / "fresh.db")

    with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
        SqliteDatabase(path).close()

    assert "character" in _raw_columns(path, "sessions")
    assert _raw_version(path) == 15
    records = _migrated_records(caplog)
    assert len(records) == 1
    assert records[0].__dict__["from"] == 0
    assert records[0].to == 15


def test_t04_half_applied_step_is_skipped_without_error(tmp_path):
    path = str(tmp_path / "half.db")
    _make_v1_db(path, extra_statements=("ALTER TABLE sessions ADD COLUMN character TEXT",))

    SqliteDatabase(path).close()

    assert _raw_version(path) == 15
    assert _raw_columns(path, "sessions").count("character") == 1


def test_t05_failing_step_rolls_back_and_raises(tmp_path, monkeypatch):
    path = str(tmp_path / "broken.db")
    bogus = (11, "sessions", "bogus", "ALTER TABLE no_such_table ADD COLUMN x TEXT")
    monkeypatch.setattr(db_module, "_MIGRATIONS", [*db_module._MIGRATIONS, bogus])

    with pytest.raises(sqlite3.OperationalError):
        SqliteDatabase(path)

    assert _raw_version(path) == 15
    assert "bogus" not in _raw_columns(path, "sessions")

    monkeypatch.undo()
    SqliteSessionStore(path).close()
    assert _raw_version(path) == 15


def test_t06_newer_schema_is_never_lowered(tmp_path, caplog):
    path = str(tmp_path / "newer.db")
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA user_version = 99")

    with caplog.at_level(logging.WARNING, logger=LOGGER_NAME):
        database = SqliteDatabase(path)
    database.close()

    assert _raw_version(path) == 99
    warnings = [
        r
        for r in caplog.records
        if r.name == LOGGER_NAME
        and r.levelno == logging.WARNING
        and r.getMessage() == "store.schema_newer_than_code"
    ]
    assert len(warnings) == 1
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall() == []


def test_fresh_store_has_world_table():
    store = SqliteSessionStore(":memory:")
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(world_entities)")]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
    finally:
        store.close()

    assert len(columns) == 10
    assert version == 15


def test_fresh_store_has_evidence_column():
    store = SqliteSessionStore(":memory:")
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(world_entities)")]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
        created = store.create_entity(name="Mira")
        read_back = store.get_entity(created["id"])
    finally:
        store.close()

    assert len(columns) == 10
    assert "evidence" in columns
    assert version == 15
    assert read_back["evidence"] is None


def test_fresh_store_has_canon_column():
    store = SqliteSessionStore(":memory:")
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(messages)")]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
        store.create_session("s")
        created = store.create_message("s", "m1", {"content": "hi"})
        listed = store.list_messages("s")
    finally:
        store.close()

    assert "canon" in columns
    assert version == 15
    assert created["canon"] is True
    assert [m["canon"] for m in listed] == [True]


def test_fresh_store_has_encounter_column():
    store = SqliteSessionStore(":memory:")
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(sessions)")]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
    finally:
        store.close()

    assert "encounter" in columns
    assert version == 15


def test_v5_file_preserves_rows_and_gains_encounter_column(tmp_path):
    path = str(tmp_path / "v5.db")
    _make_v5_db(path)

    store = SqliteSessionStore(path)
    try:
        assert [m["id"] for m in store.list_messages("s-old")] == ["m-old"]
        assert store.get_encounter("s-old") is None
    finally:
        store.close()

    assert "encounter" in _raw_columns(path, "sessions")
    assert _raw_version(path) == 15


def test_null_and_zero_canon_read_back():
    store = SqliteSessionStore(":memory:")
    try:
        store.create_session("s")
        store.create_message("s", "m-null", {"content": "a"})
        store.create_message("s", "m-zero", {"content": "b"})
        store._db.conn.execute("UPDATE messages SET canon = NULL WHERE id = 'm-null'")
        store._db.conn.execute("UPDATE messages SET canon = 0 WHERE id = 'm-zero'")
        store._db.conn.commit()
        by_id = {m["id"]: m for m in store.list_messages("s")}
    finally:
        store.close()

    assert by_id["m-null"]["canon"] is True
    assert by_id["m-zero"]["canon"] is False


@pytest.mark.parametrize(
    "make_db",
    [_make_v1_db, _make_v2_db, _make_v3_db, _make_v4_db],
    ids=["v1", "v2", "v3", "v4"],
)
def test_v1_to_v4_files_upgrade(tmp_path, caplog, make_db):
    path = str(tmp_path / "old.db")
    make_db(path)

    with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
        store = SqliteSessionStore(path)
    try:
        messages = store.list_messages("s-old")
        assert [m["id"] for m in messages] == ["m-old"]
        assert messages[0]["canon"] is True
    finally:
        store.close()

    assert "canon" in _raw_columns(path, "messages")
    assert "evidence" in _raw_columns(path, "world_entities")
    assert len(_raw_columns(path, "world_entities")) == 10
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT COUNT(*) FROM world_entities").fetchone() == (0,)
    assert _raw_version(path) == 15
    assert len(_migrated_records(caplog)) == 1

    caplog.clear()
    SqliteSessionStore(path).close()
    assert _raw_version(path) == 15
    assert _migrated_records(caplog) == []


def test_v4_file_keeps_entity_row_with_null_evidence(tmp_path):
    path = str(tmp_path / "v4.db")
    _make_v4_db(
        path,
        extra_statements=(
            "INSERT INTO world_entities (id, session_id, kind, name, created_at, updated_at) "
            "VALUES ('e-1', NULL, 'npc', 'Mira', '2026-01-01T00:00:00+00:00', "
            "'2026-01-01T00:00:00+00:00')",
        ),
    )

    store = SqliteSessionStore(path)
    try:
        assert store.get_entity("e-1")["name"] == "Mira"
        assert store.get_entity("e-1")["evidence"] is None
    finally:
        store.close()

    assert _raw_version(path) == 15
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT evidence FROM world_entities").fetchall() == [(None,)]


def test_table_step_is_idempotent(tmp_path):
    path = str(tmp_path / "half.db")
    _make_v2_db(
        path,
        extra_statements=(
            WORLD_ENTITIES_DDL,
            "INSERT INTO world_entities (id, session_id, kind, name, created_at, updated_at) "
            "VALUES ('e-1', 's-old', 'npc', 'Mira', '2026-01-01T00:00:00+00:00', "
            "'2026-01-01T00:00:00+00:00')",
        ),
    )

    SqliteSessionStore(path).close()

    assert _raw_version(path) == 15
    with closing(sqlite3.connect(path)) as conn:
        assert conn.execute("SELECT id, name FROM world_entities").fetchall() == [("e-1", "Mira")]


def test_fresh_store_has_campaign_notes_table():
    store = SqliteSessionStore(":memory:")
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(campaign_notes)")]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
    finally:
        store.close()

    assert columns == ["id", "session_id", "title", "content", "created_at", "updated_at"]
    assert version == 15


def test_v6_file_preserves_rows_and_gains_campaign_notes_table(tmp_path):
    path = str(tmp_path / "v6.db")
    _make_v6_db(path)

    store = SqliteSessionStore(path)
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(campaign_notes)")]
        count = store._db.conn.execute("SELECT COUNT(*) FROM sessions WHERE id='s-old'").fetchone()[
            0
        ]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
    finally:
        store.close()

    assert columns == ["id", "session_id", "title", "content", "created_at", "updated_at"]
    assert count == 1
    assert version == 15
    assert _raw_version(path) == 15


def test_fresh_store_has_mutation_audit_table():
    store = SqliteSessionStore(":memory:")
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(mutation_audit)")]
        version = store._db.conn.execute("PRAGMA user_version").fetchone()[0]
    finally:
        store.close()

    assert columns == [
        "id",
        "timestamp",
        "source",
        "command",
        "session_id",
        "target_type",
        "target_id",
        "outcome",
        "reason",
    ]
    assert version == 15


def test_v7_file_preserves_rows_and_gains_mutation_audit_table(tmp_path):
    path = str(tmp_path / "v7.db")
    _make_v7_db(
        path,
        extra_statements=(
            "INSERT INTO campaign_notes "
            "(id, session_id, title, content, created_at, updated_at) "
            "VALUES ('n-old', 's-old', 'Legacy note', 'preserved', "
            "'2026-01-01T00:00:00+00:00', '2026-01-01T00:00:00+00:00')",
        ),
    )

    store = SqliteSessionStore(path)
    try:
        columns = [row[1] for row in store._db.conn.execute("PRAGMA table_info(mutation_audit)")]
        count = store._db.conn.execute("SELECT COUNT(*) FROM sessions WHERE id='s-old'").fetchone()[
            0
        ]
        note_columns = [
            row[1] for row in store._db.conn.execute("PRAGMA table_info(campaign_notes)")
        ]
        note = store.get_note("n-old")
    finally:
        store.close()

    assert "timestamp" in columns
    assert count == 1
    assert note_columns == ["id", "session_id", "title", "content", "created_at", "updated_at"]
    assert note["title"] == "Legacy note"
    assert note["content"] == "preserved"
    assert _raw_version(path) == 15


def test_v8_file_reaches_v10_and_reopens_as_noop(tmp_path, caplog):
    path = str(tmp_path / "v8.db")
    _make_v8_db(
        path,
        extra_statements=(
            "INSERT INTO messages "
            "(session_id, id, client_message_id, role, content, status, meta, "
            "created_at, updated_at) VALUES "
            "('s-old', 'm-extra', 'cm-extra', 'user', 'hello', 'done', '{}', "
            "'2026-01-01T00:00:01+00:00', '2026-01-01T00:00:01+00:00')",
            "INSERT INTO world_entities "
            "(id, session_id, kind, name, created_at, updated_at) VALUES "
            "('e-old', 's-old', 'npc', 'Mira', "
            "'2026-01-01T00:00:00+00:00', '2026-01-01T00:00:00+00:00')",
        ),
    )

    with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
        store = SqliteSessionStore(path)
    try:
        assert {message["id"] for message in store.list_messages("s-old")} == {
            "m-old",
            "m-extra",
        }
        assert [entity["id"] for entity in store.list_entities("s-old")] == ["e-old"]
        assert "campaign_prompt" in _raw_columns(path, "sessions")
        assert (
            store._db.conn.execute(
                "SELECT 1 FROM sqlite_master "
                "WHERE type='table' AND name='session_campaign_entities'"
            ).fetchone()
            is not None
        )
        assert _raw_version(path) == 15
    finally:
        store.close()

    caplog.clear()
    with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
        reopened = SqliteSessionStore(path)
    reopened.close()
    assert _raw_version(path) == 15
    assert _migrated_records(caplog) == []
