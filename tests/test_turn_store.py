import sqlite3
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

import pytest

from app.repos import SqliteSessionStore
from app.repos.repo_helpers import deepcopy_json, validated_turn_draft
from app.schemas.turn import TurnDraft


def open_store():
    store = SqliteSessionStore(":memory:")
    store.create_session(
        "s-1",
        {
            "id": "char-1",
            "identity": {"name": "Aria"},
            "hit_points": {"current": 10, "maximum": 20, "temporary": 0},
            "conditions": [],
        },
    )
    return store


def draft(draft_id="d-1", revision=1, lifecycle="active"):
    return TurnDraft(
        draft_id=draft_id,
        session_id="s-1",
        revision=revision,
        lifecycle=lifecycle,
        prompt="I attack",
        plan={"actor_id": "hero-1", "steps": [{"kind": "action", "action_id": "attack"}]},
    )


def test_turn_draft_and_deepcopy_helpers_do_not_share_mutable_state():
    original = draft()
    validated = validated_turn_draft(original)
    validated_dump = validated.model_dump(mode="json")
    validated_dump["plan"]["steps"][0]["action_id"] = "changed"
    assert original.model_dump(mode="json")["plan"]["steps"][0]["action_id"] == "attack"

    value = {"nested": ["one"]}
    copied = deepcopy_json(value)
    copied["nested"].append("two")
    assert value == {"nested": ["one"]}


def test_draft_save_update_cancel_survive_reopen_and_return_copies(tmp_path):
    path = str(tmp_path / "turn.db")
    store = SqliteSessionStore(path)
    store.create_session("s-1")
    try:
        saved = store.start_turn_draft("s-1", draft())
        saved["prompt"] = "mutated"
        assert store.get_turn_draft("s-1")["prompt"] == "I attack"

        updated = store.update_turn_draft("s-1", "d-1", 1, prompt="I move", plan=saved["plan"])
        assert updated["revision"] == 2
        with pytest.raises((ValueError, KeyError)):
            store.update_turn_draft("s-1", "d-1", 1, prompt="stale")

        canceled = store.cancel_turn_draft("s-1", "d-1", 2)
        assert canceled["lifecycle"] == "canceled"
    finally:
        store.close()

    reopened = SqliteSessionStore(path)
    try:
        loaded = reopened.get_turn_draft("s-1")
        assert loaded["lifecycle"] == "canceled"
        loaded["prompt"] = "copy only"
        assert reopened.get_turn_draft("s-1")["prompt"] == "I move"
    finally:
        reopened.close()


def test_commit_turn_is_atomic_idempotent_and_returns_copies():
    store = open_store()
    try:
        active = store.start_turn_draft("s-1", draft())
        result = store.commit_turn(
            "s-1",
            draft_id="d-1",
            revision=active["revision"],
            identity="commit-1",
            turn={"narration": "The hero attacks", "outcomes": []},
            final_intent={"content": "I attack", "meta": {"turn_identity": "commit-1"}},
            receipt={
                "identity": "receipt-commit-1",
                "turn_identity": "commit-1",
                "evidence": {"outcomes": []},
            },
            audit={
                "source": "turn",
                "command": "commit",
                "target_type": "character",
                "target_id": "char-1",
                "outcome": "success",
                "reason": "turn committed",
            },
        )
        first_receipt = deepcopy(result["receipt"])
        result["turn"]["narration"] = "changed"

        replay = store.commit_turn(
            "s-1",
            draft_id="d-1",
            revision=1,
            identity="commit-1",
            turn={"narration": "different"},
            final_intent={
                "content": "different declaration",
                "meta": {"turn_identity": "commit-1"},
            },
            receipt={
                "identity": "receipt-different",
                "turn_identity": "commit-1",
                "evidence": {"outcomes": ["different"]},
            },
            audit={
                "source": "turn",
                "command": "commit",
                "target_type": "character",
                "target_id": "char-1",
                "outcome": "success",
                "reason": "turn committed",
            },
        )
        assert replay["turn"]["narration"] == "The hero attacks"
        assert replay["receipt"] == first_receipt
        assert store.get_committed_turn("s-1", "d-1")["turn"]["narration"] == "The hero attacks"
        assert len(store.list_committed_turns("s-1")) == 1
        audit_count = store._db.conn.execute(
            "SELECT COUNT(*) FROM mutation_audit WHERE session_id = 's-1'"
        ).fetchone()[0]
        assert audit_count == 1
        assert store.get_turn_draft("s-1")["lifecycle"] == "committed"
        messages = store.list_messages("s-1")
        assert len([row for row in messages if row["meta"].get("kind") == "narrative"]) == 1
        assert len([row for row in messages if row["meta"].get("kind") == "admin"]) == 1
        final = next(row for row in messages if row["meta"].get("final_intent"))
        receipt = next(row for row in messages if row["meta"].get("receipt"))
        assert final["role"] == "user"
        assert final["content"] == "I attack"
        assert receipt["role"] == "assistant"
        assert receipt["meta"]["receipt_identity"] == "receipt-commit-1"
        assert receipt["meta"]["turn_identity"] == "commit-1"
        resolution = receipt["meta"]["evidence"]["resolution"]
        assert resolution["turn_identity"] == "commit-1"
        assert resolution["receipt_identity"] == "receipt-commit-1"
        assert resolution["turn_id"] == store.get_committed_turn("s-1", "commit-1")["id"]
        assert resolution["prompt"] == "I attack"
        assert resolution["plan"]["actor_id"] == "hero-1"
        assert resolution["plan"]["steps"][0]["action_id"] == "attack"
        assert resolution["outcomes"] == []
        assert resolution["tool_results"] == []
        assert resolution["audit"]["target_id"] == "char-1"
        with store._db.read() as conn:
            legacy = conn.execute("SELECT character FROM sessions WHERE id = 's-1'").fetchone()[
                "character"
            ]
            canonical = conn.execute(
                "SELECT data, updated_at FROM characters WHERE id = 'char-1'"
            ).fetchone()
        assert legacy is None
        assert canonical["data"]
        assert canonical["updated_at"]
    finally:
        store.close()


def test_commit_turn_updates_linked_canonical_character_atomically():
    store = open_store()
    store.start_turn_draft("s-1", draft())
    try:
        changed = {
            "id": "char-1",
            "identity": {"name": "Aria"},
            "hit_points": {"current": 4, "maximum": 20, "temporary": 0},
            "conditions": [],
        }
        store.commit_turn(
            "s-1",
            draft_id="d-1",
            revision=1,
            identity="character-update",
            turn={"narration": "hit"},
            character=changed,
            audit={
                "source": "turn",
                "command": "commit",
                "target_type": "character",
                "target_id": "char-1",
                "outcome": "success",
                "reason": "damage",
            },
        )
        assert store.get_character("s-1")["hit_points"]["current"] == 4
        with store._db.read() as conn:
            assert (
                conn.execute("SELECT character FROM sessions WHERE id = 's-1'").fetchone()[
                    "character"
                ]
                is None
            )
            assert (
                len(
                    conn.execute("SELECT * FROM mutation_audit WHERE session_id = 's-1'").fetchall()
                )
                == 1
            )
            assert (
                len(
                    conn.execute(
                        "SELECT * FROM committed_turns WHERE session_id = 's-1'"
                    ).fetchall()
                )
                == 1
            )
    finally:
        store.close()


def test_commit_rejections_and_sqlite_failure_roll_back():
    store = open_store()
    store.start_turn_draft("s-1", draft())
    try:
        before = store.get_turn_draft("s-1")
        with pytest.raises(KeyError):
            store.commit_turn("missing", draft_id="d-1", revision=1, identity="x", turn={})
        with pytest.raises(ValueError, match=".+"):
            store.commit_turn("s-1", draft_id="foreign", revision=1, identity="y", turn={})
        with pytest.raises(ValueError, match=".+"):
            store.commit_turn("s-1", draft_id="d-1", revision=99, identity="z", turn={})
        assert store.get_turn_draft("s-1") == before
        assert store.list_committed_turns("s-1") == []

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
                if "INSERT INTO committed_turns" in sql:
                    raise sqlite3.OperationalError("injected")
                return real_conn.execute(sql, params)

        store._db._conn = FailingConnection()
        try:
            with pytest.raises(sqlite3.OperationalError):
                store.commit_turn(
                    "s-1",
                    draft_id="d-1",
                    revision=1,
                    identity="failed",
                    turn={"narration": "rollback"},
                    character={
                        "id": "char-1",
                        "identity": {"name": "Aria"},
                        "hit_points": {
                            "current": 1,
                            "maximum": 20,
                            "temporary": 0,
                        },
                        "conditions": [],
                    },
                )
        finally:
            store._db._conn = real_conn

        assert store.get_character("s-1")["hit_points"]["current"] == 10
        assert store.get_turn_draft("s-1") == before
        assert store.list_committed_turns("s-1") == []
    finally:
        store.close()


def test_commit_turn_character_update_requires_the_linked_target():
    store = SqliteSessionStore(":memory:")
    store.create_session("bare")
    store.start_turn_draft(
        "bare",
        TurnDraft(
            draft_id="bare-draft",
            session_id="bare",
            revision=1,
            lifecycle="active",
            prompt="commit",
            plan={"actor_id": "char-1", "steps": []},
        ),
    )
    try:
        with pytest.raises(ValueError, match="linked session character"):
            store.commit_turn(
                "bare",
                draft_id="bare-draft",
                revision=1,
                identity="missing-link",
                turn={},
                character={
                    "id": "char-1",
                    "identity": {"name": "Aria"},
                    "hit_points": {"current": 10, "maximum": 20},
                },
            )
        assert store.list_committed_turns("bare") == []
        assert store.get_turn_draft("bare")["lifecycle"] == "active"

        linked = open_store()
        linked.start_turn_draft("s-1", draft())
        try:
            with pytest.raises(ValueError, match="does not belong"):
                linked.commit_turn(
                    "s-1",
                    draft_id="d-1",
                    revision=1,
                    identity="wrong-target",
                    turn={},
                    character={
                        "id": "other",
                        "identity": {"name": "Other"},
                        "hit_points": {"current": 10, "maximum": 20},
                    },
                )
            assert linked.get_character("s-1")["id"] == "char-1"
            assert linked.list_committed_turns("s-1") == []
        finally:
            linked.close()
    finally:
        store.close()


def test_commit_receipt_and_final_intent_survive_reopen_and_replay(tmp_path):
    path = str(tmp_path / "replay.db")
    store = SqliteSessionStore(path)
    store.create_session("s-1")
    store.start_turn_draft("s-1", draft())
    store.commit_turn(
        "s-1",
        draft_id="d-1",
        revision=1,
        identity="commit-reopen",
        turn={"prompt": "I attack", "outcomes": []},
        final_intent={"content": "I attack", "meta": {}},
        receipt={"identity": "receipt-reopen", "turn_identity": "commit-reopen", "evidence": {}},
    )
    store.close()

    reopened = SqliteSessionStore(path)
    try:
        replay = reopened.commit_turn(
            "s-1",
            draft_id="d-1",
            revision=1,
            identity="commit-reopen",
            turn={"prompt": "different", "outcomes": ["different"]},
        )
        assert replay["turn"]["prompt"] == "I attack"
        messages = reopened.list_messages("s-1")
        finals = [row for row in messages if row["meta"].get("final_intent")]
        receipts = [row for row in messages if row["meta"].get("receipt")]
        assert len(finals) == 1
        assert len(receipts) == 1
        assert receipts[0]["meta"]["receipt_identity"] == "receipt-reopen"
    finally:
        reopened.close()


def test_receipt_insert_failure_rolls_back_turn_and_messages():
    store = open_store()
    store.start_turn_draft("s-1", draft())
    real_conn = store._db.conn

    class FailingReceiptConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, traceback):
            if exc_type is not None:
                real_conn.rollback()
                return False
            real_conn.commit()
            return False

        def execute(self, sql, params=()):
            if "INSERT OR IGNORE INTO messages" in sql and params[3].find('"kind": "admin"') >= 0:
                raise sqlite3.OperationalError("receipt insert injected")
            return real_conn.execute(sql, params)

    store._db._conn = FailingReceiptConnection()
    try:
        with pytest.raises(sqlite3.OperationalError):
            store.commit_turn(
                "s-1",
                draft_id="d-1",
                revision=1,
                identity="receipt-failure",
                turn={"prompt": "I attack", "outcomes": []},
                final_intent={"content": "I attack"},
                receipt={
                    "identity": "receipt-failure",
                    "turn_identity": "receipt-failure",
                    "evidence": {},
                },
            )
    finally:
        store._db._conn = real_conn

    assert store.get_turn_draft("s-1")["lifecycle"] == "active"
    assert store.list_committed_turns("s-1") == []
    assert store.list_messages("s-1") == []
    store.close()


def test_committed_turn_has_no_update_api():
    store = open_store()
    assert not hasattr(store, "update_committed_turn")


def test_concurrent_draft_starts_resume_one_identity_without_overwrite():
    store = open_store()
    first = draft(draft_id="d-first", revision=1)
    second = draft(draft_id="d-second", revision=1)
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(
                pool.map(
                    lambda value: store.start_turn_draft("s-1", value),
                    (first, second),
                )
            )
        assert results[0]["draft_id"] == results[1]["draft_id"]
        assert store.get_turn_draft("s-1")["draft_id"] == results[0]["draft_id"]
        with pytest.raises(ValueError, match="stale"):
            store.update_turn_draft("s-1", results[0]["draft_id"], 99, prompt="stale")
        assert store.get_turn_draft("s-1")["prompt"] == "I attack"
    finally:
        store.close()
