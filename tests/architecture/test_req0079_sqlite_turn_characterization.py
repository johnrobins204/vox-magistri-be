"""Bounded characterization of real SQLite turn commits (REQ-0079)."""

import json
import sqlite3
from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from app.repos.db import SqliteDatabase
from app.repos.repo_helpers import prepare_commit_message_bundle
from app.repos.sessions import SqliteSessionRepo
from app.repos.turns import SqliteTurnRepo

SESSION_ID = "session-0079"
TURN_IDENTITY = "commit-0079"
DRAFT_ID = "draft-0079"
FINAL_MESSAGE_ID = "turn-final-6257f80c7159c39fc079b556"
RECEIPT_MESSAGE_ID = "turn-receipt-6257f80c7159c39fc079b556"


def _character(hit_points: int = 10) -> dict[str, Any]:
    return {
        "id": "character-0079",
        "identity": {"name": "Aria"},
        "hit_points": {
            "current": hit_points,
            "maximum": 20,
            "temporary": 0,
        },
        "conditions": [],
    }


def _encounter() -> dict[str, Any]:
    return {
        "id": "encounter-0079",
        "active": True,
        "round": 3,
        "active_participant_id": "participant-0079",
        "participants": [
            {
                "id": "participant-0079",
                "name": "Goblin",
                "side": "hostile",
                "initiative": 12,
                "hp_current": 4,
                "hp_max": 7,
                "conditions": [],
                "character_link": False,
                "order": 0,
                "npc_profile": None,
            }
        ],
        "ruleset": "5.5e",
        "actor_economies": {
            "participant-0079": {
                "updated_at": "2026-12-12T19:55:00Z",
                "participant_id": "participant-0079",
                "ruleset": "5.5e",
                "movement": {
                    "updated_at": "2026-12-12T19:55:00Z",
                    "walk_remaining": 0,
                    "fly_remaining": 0,
                    "swim_remaining": 0,
                    "climb_remaining": 0,
                    "burrow_remaining": 0,
                },
                "finite": {
                    "updated_at": "2026-12-12T19:55:00Z",
                    "action_remaining": 1,
                    "bonus_remaining": 1,
                    "reaction_remaining": 1,
                },
                "plan": {
                    "updated_at": "2026-12-12T19:55:00Z",
                    "total_steps": 0,
                    "completed_steps": 0,
                },
            }
        },
    }


def _draft() -> dict[str, Any]:
    return {
        "draft_id": DRAFT_ID,
        "session_id": SESSION_ID,
        "revision": 4,
        "lifecycle": "active",
        "prompt": "I strike the goblin.",
        "plan": {
            "actor_id": "character-0079",
            "ruleset": "5.5e",
            "steps": [
                {
                    "kind": "action",
                    "action_id": "attack",
                    "ruleset": "5.5e",
                    "tool": None,
                    "args": None,
                    "target_id": None,
                    "target_ids": [],
                }
            ],
        },
        "validation": {"valid": True, "errors": [], "guidance": []},
    }


def _turn() -> dict[str, Any]:
    shared_effect = {
        "kind": "resource",
        "resource_id": "action",
        "before": 1,
        "after": 0,
    }
    return {
        "prompt": "I strike the goblin.",
        "narration": "The blade flashes toward the goblin.",
        "plan": {
            "actor_id": "character-0079",
            "steps": [{"kind": "action", "action_id": "attack"}],
        },
        "outcomes": [
            {
                "name": "hit",
                "result": {
                    "damage": 6,
                    "meta": {"committed_effect": shared_effect},
                },
            }
        ],
        "tool_results": [
            {
                "tool": "attack",
                "result": {
                    "roll": {"natural": 17, "total": 22},
                    "meta": {"committed_effect": deepcopy(shared_effect)},
                },
            }
        ],
    }


def _audit() -> dict[str, Any]:
    return {
        "source": "rest",
        "command": "commit_turn",
        "target_type": "character",
        "target_id": "character-0079",
        "outcome": "success",
        "reason": "character hit points changed by the committed turn",
    }


def _receipt() -> dict[str, Any]:
    return {
        "identity": "receipt:0079",
        "turn_identity": TURN_IDENTITY,
        "content": "Committed turn receipt: one action spent.",
        "evidence": {
            "checks": {"attack": [17, 22]},
            "costs": [{"resource": "action", "amount": 1}],
        },
    }


def _commit_payload() -> dict[str, Any]:
    return {
        "draft_id": DRAFT_ID,
        "revision": 4,
        "identity": TURN_IDENTITY,
        "turn": _turn(),
        "character": _character(4),
        "encounter": _encounter(),
        "economy": {
            "resources": [{"id": "action", "remaining": 0}],
            "nested": {"original": True},
        },
        "audit": _audit(),
        "final_intent": {
            "content": "I commit to striking the goblin.",
            "meta": {"not_persisted": {"as_final_content": True}},
        },
        "receipt": _receipt(),
    }


def _prepare_database(database_path: str | Path) -> tuple[SqliteDatabase, SqliteTurnRepo]:
    database = SqliteDatabase(str(database_path))
    sessions = SqliteSessionRepo(database)
    turns = SqliteTurnRepo(database)
    sessions.create_session(SESSION_ID, _character())
    turns.start_turn_draft(SESSION_ID, _draft())
    return database, turns


def _raw_rows(database: SqliteDatabase, query: str, params: tuple[Any, ...] = ()) -> list[dict]:
    with database.read() as conn:
        return [dict(row) for row in conn.execute(query, params).fetchall()]


def _persisted_snapshot(database: SqliteDatabase) -> dict[str, list[dict]]:
    queries = {
        "sessions": "SELECT * FROM sessions WHERE id = ?",
        "characters": (
            "SELECT characters.* FROM characters "
            "JOIN session_characters ON session_characters.character_id = characters.id "
            "WHERE session_characters.session_id = ?"
        ),
        "session_characters": "SELECT * FROM session_characters WHERE session_id = ?",
        "audit": "SELECT * FROM mutation_audit WHERE session_id = ? ORDER BY id",
        "committed_turns": "SELECT * FROM committed_turns WHERE session_id = ? ORDER BY id",
        "messages": "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
    }
    return {name: _raw_rows(database, query, (SESSION_ID,)) for name, query in queries.items()}


def test_prepare_commit_message_bundle_preserves_exact_current_resolution_without_mutation() -> (
    None
):
    prepared = _turn()
    audit = {
        **_audit(),
        "timestamp": datetime(2026, 12, 12, 19, 55, tzinfo=UTC),
    }
    character = _character(4)
    encounter = _encounter()
    economy = {"resources": [{"id": "action", "remaining": 0}]}
    receipt = _receipt()
    original_inputs = deepcopy((prepared, audit, character, encounter, economy, receipt))

    bundle = prepare_commit_message_bundle(
        SESSION_ID,
        TURN_IDENTITY,
        _commit_payload()["final_intent"],
        receipt,
        prepared,
        turn_id="turn-row-0079",
        draft_id=DRAFT_ID,
        revision=4,
        prompt="draft prompt fallback",
        plan={"fallback": True},
        character=character,
        encounter=encounter,
        economy=economy,
        audit=audit,
    )

    committed_effect = {
        "kind": "resource",
        "resource_id": "action",
        "before": 1,
        "after": 0,
    }
    expected_resolution = {
        "turn_id": "turn-row-0079",
        "draft_id": DRAFT_ID,
        "revision": 4,
        "turn_identity": TURN_IDENTITY,
        "receipt_id": RECEIPT_MESSAGE_ID,
        "receipt_identity": "receipt:0079",
        "prompt": "I strike the goblin.",
        "plan": prepared["plan"],
        "normalized_plan": prepared["plan"],
        "outcomes": prepared["outcomes"],
        "tool_results": prepared["tool_results"],
        "committed_effects": [committed_effect],
        "character": character,
        "encounter": encounter,
        "economy": economy,
        "audit": {
            **_audit(),
            "timestamp": "2026-12-12T19:55:00+00:00",
        },
    }
    expected_evidence = {
        "checks": {"attack": [17, 22]},
        "costs": [{"resource": "action", "amount": 1}],
        "resolution": expected_resolution,
    }
    assert bundle == {
        "final_id": FINAL_MESSAGE_ID,
        "receipt_id": RECEIPT_MESSAGE_ID,
        "content": "I commit to striking the goblin.",
        "receipt_content": "Committed turn receipt: one action spent.",
        "receipt_identity": "receipt:0079",
        "evidence": expected_evidence,
        "final_meta": {
            "kind": "narrative",
            "turn_identity": TURN_IDENTITY,
            "final_intent": True,
        },
        "receipt_meta": {
            "kind": "admin",
            "turn_identity": TURN_IDENTITY,
            "receipt": True,
            "receipt_identity": "receipt:0079",
            "evidence": expected_evidence,
        },
    }
    assert (prepared, audit, character, encounter, economy, receipt) == original_inputs
    assert isinstance(bundle["evidence"]["resolution"]["revision"], int)


def test_file_backed_commit_persists_exact_current_rows_and_receipt_resolution(
    tmp_path: Path,
) -> None:
    database_path = tmp_path / "req0079.sqlite3"
    database, turns = _prepare_database(database_path)
    try:
        result = turns.commit_turn(SESSION_ID, **_commit_payload())

        session_rows = _raw_rows(
            database,
            "SELECT * FROM sessions WHERE id = ?",
            (SESSION_ID,),
        )
        assert len(session_rows) == 1
        session = session_rows[0]
        with database.read() as conn:
            session_columns = {
                row["name"] for row in conn.execute("PRAGMA table_info(sessions)").fetchall()
            }
            character_link = dict(
                conn.execute(
                    "SELECT session_id, character_id FROM session_characters WHERE session_id = ?",
                    (SESSION_ID,),
                ).fetchone()
            )
            user_version = conn.execute("PRAGMA user_version").fetchone()[0]
        assert "created_at" in session_columns
        assert "created" not in session_columns
        assert session["created_at"]
        assert session["character"] is None
        assert character_link == {
            "session_id": SESSION_ID,
            "character_id": "character-0079",
        }
        assert user_version == 15
        persisted_draft = json.loads(session["turn_draft"])
        assert persisted_draft == {
            **_draft(),
            "lifecycle": "committed",
        }
        assert isinstance(persisted_draft["revision"], int)
        assert json.loads(session["encounter"]) == _encounter()

        character_rows = _raw_rows(
            database,
            "SELECT * FROM characters WHERE id = ?",
            ("character-0079",),
        )
        persisted_character = json.loads(character_rows[0]["data"])
        assert persisted_character["id"] == "character-0079"
        assert persisted_character["identity"]["name"] == "Aria"
        assert persisted_character["hit_points"]["current"] == 4

        turn_rows = _raw_rows(
            database,
            "SELECT * FROM committed_turns WHERE session_id = ?",
            (SESSION_ID,),
        )
        assert len(turn_rows) == 1
        turn_row = turn_rows[0]
        assert turn_row["id"] == result["id"]
        assert turn_row["draft_id"] == DRAFT_ID
        assert turn_row["revision"] == 4
        assert isinstance(turn_row["revision"], int)
        assert turn_row["identity"] == TURN_IDENTITY
        assert json.loads(turn_row["turn"]) == _turn()

        audit_rows = _raw_rows(
            database,
            "SELECT * FROM mutation_audit WHERE session_id = ?",
            (SESSION_ID,),
        )
        assert len(audit_rows) == 1
        assert {key: audit_rows[0][key] for key in _audit()} == _audit()

        message_rows = _raw_rows(
            database,
            "SELECT id, role, content, status, meta "
            "FROM messages WHERE session_id = ? ORDER BY seq",
            (SESSION_ID,),
        )
        assert [
            (row["id"], row["role"], row["content"], row["status"]) for row in message_rows
        ] == [
            (
                FINAL_MESSAGE_ID,
                "user",
                "I commit to striking the goblin.",
                "completed",
            ),
            (
                RECEIPT_MESSAGE_ID,
                "assistant",
                "Committed turn receipt: one action spent.",
                "completed",
            ),
        ]
        receipt_meta = json.loads(message_rows[1]["meta"])
        expected_resolution = {
            "turn_id": result["id"],
            "draft_id": DRAFT_ID,
            "revision": 4,
            "turn_identity": TURN_IDENTITY,
            "receipt_id": RECEIPT_MESSAGE_ID,
            "receipt_identity": "receipt:0079",
            "prompt": "I strike the goblin.",
            "plan": _turn()["plan"],
            "normalized_plan": _turn()["plan"],
            "outcomes": _turn()["outcomes"],
            "tool_results": _turn()["tool_results"],
            "committed_effects": [_turn()["outcomes"][0]["result"]["meta"]["committed_effect"]],
            "character": persisted_character,
            "encounter": _encounter(),
            "economy": _commit_payload()["economy"],
            "audit": audit_rows[0],
        }
        assert receipt_meta == {
            "kind": "admin",
            "turn_identity": TURN_IDENTITY,
            "receipt": True,
            "receipt_identity": "receipt:0079",
            "evidence": {
                "checks": {"attack": [17, 22]},
                "costs": [{"resource": "action", "amount": 1}],
                "resolution": expected_resolution,
            },
        }
        assert json.loads(message_rows[0]["meta"]) == {
            "kind": "narrative",
            "turn_identity": TURN_IDENTITY,
            "final_intent": True,
        }
        assert result["receipt"]["evidence"] == receipt_meta["evidence"]
    finally:
        database.close()


def test_reopen_replays_original_identity_and_rejects_wrong_draft_or_revision(
    tmp_path: Path,
) -> None:
    database_path = tmp_path / "req0079-replay.sqlite3"
    database, turns = _prepare_database(database_path)
    original = turns.commit_turn(SESSION_ID, **_commit_payload())
    before_reopen = _persisted_snapshot(database)
    database.close()

    reopened = SqliteDatabase(str(database_path))
    reopened_turns = SqliteTurnRepo(reopened)
    try:
        replay = reopened_turns.commit_turn(
            SESSION_ID,
            draft_id=DRAFT_ID,
            revision=4,
            identity=TURN_IDENTITY,
            turn={
                "prompt": "changed replay payload",
                "outcomes": [{"changed": True}],
            },
            character=_character(1),
            encounter=None,
            economy={"changed": True},
            audit={
                **_audit(),
                "reason": "changed replay audit",
            },
            final_intent={"content": "changed final intent"},
            receipt={"identity": "changed receipt", "evidence": {"changed": True}},
        )

        assert replay == {
            "id": original["id"],
            "session_id": SESSION_ID,
            "draft_id": DRAFT_ID,
            "revision": 4,
            "identity": TURN_IDENTITY,
            "turn": _turn(),
            "committed_at": original["committed_at"],
            "receipt": {
                "identity": "receipt:0079",
                "turn_identity": TURN_IDENTITY,
                "message_id": RECEIPT_MESSAGE_ID,
                "final_intent_message_id": FINAL_MESSAGE_ID,
                "evidence": original["receipt"]["evidence"],
            },
        }
        after_replay = _persisted_snapshot(reopened)
        assert after_replay == before_reopen
        assert len(after_replay["committed_turns"]) == 1
        assert len(after_replay["audit"]) == 1
        assert [row["id"] for row in after_replay["messages"]] == [
            FINAL_MESSAGE_ID,
            RECEIPT_MESSAGE_ID,
        ]
        assert json.loads(after_replay["committed_turns"][0]["turn"]) == _turn()
        assert (
            json.loads(after_replay["messages"][1]["meta"])["evidence"]
            == original["receipt"]["evidence"]
        )

        for invalid_header in (
            {"draft_id": "different-draft", "revision": 4},
            {"draft_id": DRAFT_ID, "revision": 3},
        ):
            with pytest.raises(ValueError, match="different draft"):
                reopened_turns.commit_turn(
                    SESSION_ID,
                    **invalid_header,
                    identity=TURN_IDENTITY,
                    turn={"prompt": "must not persist"},
                )
            assert _persisted_snapshot(reopened) == after_replay
    finally:
        reopened.close()


def test_late_receipt_insert_failure_rolls_back_all_real_sqlite_state_and_retry_succeeds() -> None:
    database, turns = _prepare_database(":memory:")
    before = _persisted_snapshot(database)
    try:
        with database.transaction() as conn:
            conn.execute(
                "CREATE TRIGGER abort_receipt_insert "
                "BEFORE INSERT ON messages "
                "WHEN NEW.role = 'assistant' "
                "BEGIN SELECT RAISE(ABORT, 'receipt trigger'); END"
            )

        with pytest.raises(sqlite3.IntegrityError, match="receipt trigger"):
            turns.commit_turn(SESSION_ID, **_commit_payload())

        assert _persisted_snapshot(database) == before
        with database.transaction() as conn:
            conn.execute("DROP TRIGGER abort_receipt_insert")

        committed = turns.commit_turn(SESSION_ID, **_commit_payload())
        after = _persisted_snapshot(database)
        assert len(after["committed_turns"]) == 1
        assert len(after["audit"]) == 1
        assert len(after["messages"]) == 2
        assert json.loads(after["sessions"][0]["turn_draft"])["lifecycle"] == "committed"
        assert json.loads(after["sessions"][0]["encounter"]) == _encounter()
        persisted_character = json.loads(after["characters"][0]["data"])
        assert persisted_character["id"] == "character-0079"
        assert persisted_character["hit_points"]["current"] == 4
        assert committed["receipt"]["message_id"] == RECEIPT_MESSAGE_ID
    finally:
        database.close()
