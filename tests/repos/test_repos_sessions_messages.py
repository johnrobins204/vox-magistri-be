"""Direct session/message repository contract (SPEC-0066 WP-3)."""

import sqlite3
from datetime import UTC

import pytest

from app.repos.db import SqliteDatabase
from app.repos.messages import SqliteMessageRepo
from app.repos.sessions import SqliteSessionRepo


@pytest.fixture
def repositories():
    database = SqliteDatabase(":memory:")
    yield SqliteSessionRepo(database), SqliteMessageRepo(database), database
    database.close()


def _character(hit_points: int = 10) -> dict:
    return {
        "id": "char-1",
        "identity": {"name": "Aria"},
        "hit_points": {"current": hit_points, "maximum": 20, "temporary": 0},
        "conditions": ["Blessed"],
    }


def _encounter(round_number: int = 2) -> dict:
    return {
        "id": "enc-1",
        "active": True,
        "round": round_number,
        "active_participant_id": "part-1",
        "participants": [
            {
                "id": "part-1",
                "name": "Aria",
                "side": "player",
                "initiative": 15,
                "hp_current": 10,
                "hp_max": 20,
                "character_link": True,
            }
        ],
    }


def _audit(**changes) -> dict:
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


def _insert_world_entity(database: SqliteDatabase, entity_id: str) -> None:
    with database.transaction() as conn:
        conn.execute(
            "INSERT INTO world_entities "
            "(id, session_id, kind, name, aliases, notes, status, created_at, updated_at) "
            "VALUES (?, NULL, 'npc', ?, '[]', '', 'canon', ?, ?)",
            (
                entity_id,
                entity_id,
                "2026-01-01T00:00:00+00:00",
                "2026-01-01T00:00:00+00:00",
            ),
        )


def test_direct_session_and_message_crud_match_store_contract(repositories):
    sessions, messages, database = repositories
    assert sessions.get_session("missing") is None
    assert sessions.get_session("s") is None
    assert messages.list_messages("missing") == []
    assert messages.get_message("missing", "missing") is None
    assert messages.get_by_client_id("missing", "missing") is None

    _insert_world_entity(database, "entity-1")
    _insert_world_entity(database, "entity-2")
    character = _character()
    sessions.create_session(
        "s",
        character,
        {
            "prompt": "Storm over Greyhaven",
            "selected_entity_ids": ["entity-1", "entity-2", "entity-1"],
        },
    )
    character["identity"]["name"] = "input changed"

    assert sessions.get_session("s") == []
    assert sessions.get_character("s")["identity"]["name"] == "Aria"
    assert sessions.get_campaign_setup("s") == {
        "prompt": "Storm over Greyhaven",
        "selected_entity_ids": ["entity-1", "entity-2"],
    }
    encounter_input = _encounter()
    saved_encounter = sessions.save_encounter("s", encounter_input)
    encounter_input["participants"][0]["name"] = "input changed"
    saved_encounter["participants"][0]["name"] = "result changed"
    assert sessions.get_encounter("s")["participants"][0]["name"] == "Aria"

    first = messages.create_message(
        "s",
        "m-1",
        {
            "client_message_id": "client-1",
            "role": "user",
            "content": "First",
            "meta": {"kind": "admin"},
        },
    )
    second = messages.create_message(
        "s",
        "m-2",
        {
            "client_message_id": "client-2",
            "role": "assistant",
            "content": "Second",
            "meta": {"reply_to": "m-1", "kind": "admin"},
        },
        status="completed",
    )

    assert [row["id"] for row in sessions.get_session("s")] == ["m-1", "m-2"]
    assert [row["id"] for row in messages.list_messages("s")] == ["m-1", "m-2"]
    assert messages.get_by_client_id("s", "client-1")["id"] == "m-1"
    assert messages.get_by_client_id("s", "other") is None
    assert messages.get_message("other", "m-1") is None
    assert first["created_at"].tzinfo is UTC
    assert first["created_at"] == first["updated_at"]
    assert first["status"] == "queued"
    assert second["status"] == "completed"

    messages.update_message_status("s", "m-1", "running", {"attempt": 1})
    running = messages.get_message("s", "m-1")
    assert running["status"] == "running"
    assert running["meta"] == {"kind": "admin", "attempt": 1}
    assert running["updated_at"] >= running["created_at"]

    revised = messages.update_message(
        "s",
        "m-2",
        content="Changed",
        canon=False,
        meta={"tool": "rules"},
        reason="regenerate",
    )
    assert revised["content"] == "Changed"
    assert revised["canon"] is False
    assert revised["meta"]["reply_to"] == "m-1"
    assert revised["meta"]["tool"] == "rules"
    assert revised["meta"]["revisions"][0]["content"] == "Second"
    assert revised["meta"]["revisions"][0]["reason"] == "regenerate"

    revised["meta"]["revisions"].append({"content": "mutated"})
    first["meta"]["kind"] = "mutated"
    assert len(messages.get_message("s", "m-2")["meta"]["revisions"]) == 1
    assert messages.get_message("s", "m-1")["meta"]["kind"] == "admin"


def test_direct_session_campaign_creation_rolls_back_unknown_entity(repositories):
    sessions, _messages, _database = repositories

    with pytest.raises(KeyError, match="missing"):
        sessions.create_session(
            "rolled-back",
            campaign_setup={"prompt": "Private", "selected_entity_ids": ["missing"]},
        )

    assert sessions.get_session("rolled-back") is None
    with pytest.raises(KeyError, match="missing"):
        sessions.get_campaign_setup("missing")
    with pytest.raises(KeyError, match="missing"):
        sessions.get_character("missing")
    with pytest.raises(KeyError, match="missing"):
        sessions.get_encounter("missing")


def test_direct_session_state_mutation_and_audit_are_atomic_and_isolated(repositories):
    sessions, _messages, database = repositories
    sessions.create_session("s", _character())

    changed_character = _character(7)
    changed_encounter = _encounter()
    result = sessions.commit_mutation(
        "s",
        character=changed_character,
        encounter=changed_encounter,
        audit=_audit(),
    )
    changed_character["hit_points"]["current"] = 1
    changed_encounter["participants"][0]["name"] = "input changed"
    result["character"]["hit_points"]["current"] = 99
    result["encounter"]["participants"][0]["name"] = "result changed"

    assert sessions.get_character("s")["hit_points"]["current"] == 7
    assert sessions.get_encounter("s")["participants"][0]["name"] == "Aria"
    first_audit = sessions.list_mutation_audit("s")
    assert len(first_audit) == 1
    assert first_audit[0]["timestamp"].tzinfo is UTC
    assert sessions.get_encounter("s") is not sessions.get_encounter("s")

    saved_again = sessions.save_mutation_result(
        "s",
        character=_character(6),
        audit=_audit(command="heal"),
    )
    assert saved_again["character"]["hit_points"]["current"] == 6
    assert sessions.get_character("s")["hit_points"]["current"] == 6
    assert len(sessions.list_mutation_audit("s")) == 2

    with pytest.raises(ValueError, match="does not belong"):
        sessions.commit_mutation(
            "s",
            character=_character(6) | {"id": "foreign"},
            audit=_audit(),
        )
    assert sessions.get_character("s")["hit_points"]["current"] == 6
    assert len(sessions.list_mutation_audit("s")) == 2

    with database.transaction() as conn:
        conn.execute(
            "CREATE TRIGGER fail_mutation_audit "
            "BEFORE INSERT ON mutation_audit "
            "BEGIN SELECT RAISE(ABORT, 'injected audit failure'); END"
        )
    try:
        with pytest.raises(sqlite3.IntegrityError, match="injected audit failure"):
            sessions.commit_mutation(
                "s",
                character=_character(1),
                audit=_audit(),
            )
    finally:
        with database.transaction() as conn:
            conn.execute("DROP TRIGGER fail_mutation_audit")

    assert sessions.get_character("s")["hit_points"]["current"] == 6
    assert len(sessions.list_mutation_audit("s")) == 2

    with pytest.raises(KeyError, match="missing"):
        sessions.commit_mutation("missing", character=_character(), audit=_audit())
    with pytest.raises(KeyError, match="missing"):
        sessions.list_mutation_audit("missing")


def test_direct_repositories_expose_canonical_mutation_surface(repositories):
    sessions, messages, database = repositories

    assert sessions._db is database
    assert messages._db is database
    assert callable(sessions.commit_mutation)
    assert callable(sessions.save_mutation_result)
    assert callable(sessions.list_mutation_audit)
    assert not hasattr(sessions, "list_mutation_audits")
    assert not hasattr(sessions, "close")
    assert not hasattr(messages, "close")


def test_reply_and_source_completion_commit_atomically(repositories):
    sessions, messages, database = repositories
    sessions.create_session("s")
    messages.create_message("s", "u1", {"role": "user", "content": "hello", "meta": {}})

    reply = messages.commit_inference_reply(
        "s",
        "u1",
        "answer",
        meta={"kind": "admin", "updated_by": "inference_worker"},
    )

    assert reply["meta"]["reply_to"] == "u1"
    assert reply["status"] == "completed"
    assert messages.get_message("s", "u1")["status"] == "completed"
    assert messages.get_message("s", "u1")["meta"]["updated_by"] == "inference_worker"

    with database.transaction() as conn:
        conn.execute(
            "CREATE TRIGGER fail_atomic_reply "
            "BEFORE UPDATE OF status ON messages WHEN NEW.id = 'u1' "
            "BEGIN SELECT RAISE(ABORT, 'injected failure'); END"
        )
    with pytest.raises(sqlite3.IntegrityError, match="injected failure"):
        messages.commit_inference_reply("s", "u1", "revised", meta={"kind": "admin"})

    stored_reply = messages.get_message("s", reply["id"])
    assert stored_reply["content"] == "answer"
    assert len(messages.list_messages("s")) == 2
