"""Direct turn/world repository atomicity and isolation (SPEC-0066 WP-4)."""

import sqlite3
from datetime import UTC

import pytest

from app.repos.db import SqliteDatabase
from app.repos.sessions import SqliteSessionRepo
from app.repos.turns import SqliteTurnRepo
from app.repos.world import SqliteWorldRepo


@pytest.fixture
def repositories():
    database = SqliteDatabase(":memory:")
    sessions = SqliteSessionRepo(database)
    turns = SqliteTurnRepo(database)
    world = SqliteWorldRepo(database)
    yield sessions, turns, world, database
    database.close()


def _character(hit_points: int = 10) -> dict:
    return {
        "id": "char-1",
        "identity": {"name": "Aria"},
        "hit_points": {
            "current": hit_points,
            "maximum": 20,
            "temporary": 0,
        },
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


def _draft() -> dict:
    return {
        "draft_id": "draft-1",
        "session_id": "s-1",
        "revision": 1,
        "lifecycle": "active",
        "prompt": "I attack",
        "plan": {
            "actor_id": "char-1",
            "steps": [{"kind": "action", "action_id": "attack"}],
        },
        "validation": {"valid": True, "errors": []},
    }


def _audit() -> dict:
    return {
        "source": "rest",
        "command": "commit_turn",
        "target_type": "character",
        "target_id": "char-1",
        "outcome": "success",
        "reason": "turn committed",
    }


def _commit(turns: SqliteTurnRepo, identity: str = "commit-1", **changes) -> dict:
    payload = {
        "draft_id": "draft-1",
        "revision": 1,
        "identity": identity,
        "turn": {
            "prompt": "I attack",
            "narration": "The hero attacks",
            "outcomes": [{"nested": ["hit"]}],
            "tool_results": [],
        },
        "character": _character(7),
        "encounter": _encounter(3),
        "economy": {"resources": [{"id": "action", "remaining": 0}]},
        "audit": _audit(),
        "final_intent": {
            "content": "I attack",
            "meta": {"nested": {"value": "intent"}},
        },
        "receipt": {
            "identity": f"receipt:{identity}",
            "turn_identity": identity,
            "evidence": {"outcomes": {"damage": [7]}},
        },
    }
    payload.update(changes)
    return turns.commit_turn("s-1", **payload)


def _prepare_turn(
    sessions: SqliteSessionRepo,
    turns: SqliteTurnRepo,
    *,
    session_id: str = "s-1",
) -> None:
    sessions.create_session(session_id, _character())
    turns.start_turn_draft(session_id, _draft())


def test_direct_turn_lifecycle_commit_replay_and_display_are_isolated(repositories):
    sessions, turns, _world, database = repositories
    _prepare_turn(sessions, turns)

    draft_input = _draft()
    assert turns.get_turn_draft("s-1")["draft_id"] == "draft-1"
    saved = turns.update_turn_draft(
        "s-1",
        "draft-1",
        1,
        prompt="I strike",
        plan=draft_input["plan"],
    )
    draft_input["plan"]["steps"][0]["action_id"] = "input changed"
    saved["plan"]["steps"][0]["action_id"] = "result changed"
    assert turns.get_turn_draft("s-1")["plan"]["steps"][0]["action_id"] == "attack"

    with pytest.raises(ValueError, match="stale"):
        turns.update_turn_draft("s-1", "draft-1", 1, prompt="stale")

    prepared = {
        "prompt": "I strike",
        "narration": "The strike lands",
        "outcomes": [{"nested": ["hit"]}],
        "tool_results": [],
    }
    economy = {"resources": [{"id": "action", "remaining": 0}]}
    receipt = {
        "identity": "receipt:commit-1",
        "turn_identity": "commit-1",
        "evidence": {"outcomes": {"damage": [7]}},
    }
    result = turns.commit_turn(
        "s-1",
        draft_id="draft-1",
        revision=2,
        identity="commit-1",
        turn=prepared,
        character=_character(7),
        encounter=_encounter(3),
        economy=economy,
        audit=_audit(),
        final_intent={"content": "I strike", "meta": {}},
        receipt=receipt,
    )
    prepared["outcomes"][0]["nested"].append("input changed")
    economy["resources"][0]["remaining"] = 9
    receipt["evidence"]["outcomes"]["damage"].append(99)
    result["turn"]["outcomes"][0]["nested"].append("result changed")
    result["economy"]["resources"][0]["remaining"] = 8
    result["receipt"]["evidence"]["outcomes"]["damage"].append(88)

    replay = turns.commit_turn(
        "s-1",
        draft_id="draft-1",
        revision=2,
        identity="commit-1",
        turn={"prompt": "different"},
    )
    replay["turn"]["outcomes"][0]["nested"].append("replay changed")
    replay["receipt"]["evidence"]["outcomes"]["damage"].append(77)

    stored = turns.get_committed_turn("s-1", "draft-1")
    assert stored["turn"]["outcomes"] == [{"nested": ["hit"]}]
    assert stored["receipt"]["evidence"]["outcomes"]["damage"] == [7]
    assert turns.list_committed_turns("s-1")[0]["turn"]["narration"] == "The strike lands"
    assert turns.get_committed_turn("s-1", "missing") is None
    assert turns.get_turn_draft("s-1")["lifecycle"] == "committed"
    assert sessions.get_character("s-1")["hit_points"]["current"] == 7
    assert sessions.get_encounter("s-1")["round"] == 3
    assert sessions.list_mutation_audit("s-1")[0]["timestamp"].tzinfo is UTC
    assert [row["role"] for row in SqliteSessionRepo(database).get_session("s-1")] == [
        "user",
        "assistant",
    ]

    final_message = sessions.get_session("s-1")[0]
    receipt_message = sessions.get_session("s-1")[1]
    assert final_message["meta"]["turn_identity"] == "commit-1"
    assert receipt_message["meta"]["receipt_identity"] == "receipt:commit-1"
    resolution = receipt_message["meta"]["evidence"]["resolution"]
    assert resolution["economy"] == {"resources": [{"id": "action", "remaining": 0}]}
    assert resolution["character"]["hit_points"]["current"] == 7
    assert resolution["encounter"]["round"] == 3

    display = turns.save_committed_turn_display(
        "s-1",
        "commit-1",
        status="success",
        narration="The strike lands",
        declaration_message_id=final_message["id"],
        reply_message_id=receipt_message["id"],
    )
    display["status"] = "changed"
    assert turns.get_committed_turn_display("s-1", "commit-1")["status"] == "success"
    assert not hasattr(turns, "close")


def test_direct_turn_draft_cancellation_preserves_revisioned_copy(repositories):
    sessions, turns, _world, _database = repositories
    sessions.create_session("s-1")
    started = turns.start_turn_draft("s-1", _draft())
    started["plan"]["steps"][0]["action_id"] = "input changed"

    canceled = turns.cancel_turn_draft("s-1", "draft-1", 1)
    canceled["plan"]["steps"][0]["action_id"] = "result changed"

    assert turns.get_turn_draft("s-1")["lifecycle"] == "canceled"
    assert turns.get_turn_draft("s-1")["plan"]["steps"][0]["action_id"] == "attack"
    with pytest.raises(ValueError, match="not active"):
        turns.cancel_turn_draft("s-1", "draft-1", 1)


@pytest.mark.parametrize(
    "failure_phase",
    ["draft", "state", "turn", "audit", "final_message", "receipt_message"],
)
def test_direct_commit_turn_rolls_back_every_material_phase(repositories, failure_phase):
    sessions, turns, _world, database = repositories
    _prepare_turn(sessions, turns)
    trigger_by_phase = {
        "draft": (
            "sessions",
            "UPDATE",
            "BEFORE",
            'WHEN NEW.turn_draft LIKE \'%"lifecycle": "committed"%\' '
            "BEGIN SELECT RAISE(ABORT, 'injected draft failure'); END",
        ),
        "state": (
            "sessions",
            "UPDATE",
            "BEFORE",
            "WHEN NEW.character IS NOT OLD.character "
            "BEGIN SELECT RAISE(ABORT, 'injected state failure'); END",
        ),
        "turn": (
            "committed_turns",
            "INSERT",
            "BEFORE",
            "BEGIN SELECT RAISE(ABORT, 'injected turn failure'); END",
        ),
        "audit": (
            "mutation_audit",
            "INSERT",
            "BEFORE",
            "BEGIN SELECT RAISE(ABORT, 'injected audit failure'); END",
        ),
        "final_message": (
            "messages",
            "INSERT",
            "BEFORE",
            "WHEN NEW.role = 'user' "
            "BEGIN SELECT RAISE(ABORT, 'injected final message failure'); END",
        ),
        "receipt_message": (
            "messages",
            "INSERT",
            "BEFORE",
            "WHEN NEW.role = 'assistant' "
            "BEGIN SELECT RAISE(ABORT, 'injected receipt message failure'); END",
        ),
    }
    table, event, timing, body = trigger_by_phase[failure_phase]
    with database.transaction() as conn:
        conn.execute(f"CREATE TRIGGER fail_{failure_phase} {timing} {event} ON {table} {body}")

    with pytest.raises(sqlite3.IntegrityError, match="injected"):
        _commit(turns)

    assert turns.get_turn_draft("s-1")["lifecycle"] == "active"
    assert turns.list_committed_turns("s-1") == []
    assert sessions.get_character("s-1")["hit_points"]["current"] == 10
    assert sessions.get_encounter("s-1") is None
    assert sessions.list_mutation_audit("s-1") == []
    assert sessions.get_session("s-1") == []

    with database.transaction() as conn:
        conn.execute(f"DROP TRIGGER fail_{failure_phase}")
    committed = _commit(turns)
    assert committed["identity"] == "commit-1"
    assert len(turns.list_committed_turns("s-1")) == 1


def test_direct_world_entity_and_note_scope_roundtrip_and_copy_isolation(repositories):
    sessions, _turns, world, _database = repositories
    sessions.create_session("s-2")
    aliases = ["The Black Ship"]
    evidence = {"source": "reply", "messages": [{"id": "m-1"}]}
    global_entity = world.create_entity(
        name="Greyhaven",
        kind="place",
        aliases=aliases,
        evidence=evidence,
    )
    other = world.create_entity(name="Other", kind="npc", session_id="s-2")
    sessions.create_session(
        "s-1",
        campaign_setup={
            "prompt": "Greyhaven campaign",
            "selected_entity_ids": [other["id"]],
        },
    )
    owned = world.create_entity(name="Aria", kind="npc", session_id="s-1")
    aliases.append("input changed")
    evidence["messages"][0]["id"] = "input changed"
    global_entity["aliases"].append("result changed")
    global_entity["evidence"]["messages"][0]["id"] = "result changed"

    selected = world.list_entities("s-1")
    assert {entity["id"] for entity in selected} == {
        global_entity["id"],
        owned["id"],
        other["id"],
    }
    assert {entity["id"] for entity in world.list_entities("s-2")} == {
        global_entity["id"],
        other["id"],
    }
    assert [entity["id"] for entity in world.list_entities(status="canon", kind="place")] == [
        global_entity["id"]
    ]
    assert world.get_entity(global_entity["id"])["aliases"] == ["The Black Ship"]
    assert world.get_entity(global_entity["id"])["evidence"]["messages"] == [{"id": "m-1"}]
    assert world.list_entities()[0] is not world.list_entities()[0]

    note = world.create_note(session_id="s-1", title="Camp", content="Original")
    note["title"] = "result changed"
    assert world.get_note(note["id"])["title"] == "Camp"
    assert world.list_notes("s-1")[0]["id"] == note["id"]
    assert world.list_notes("s-2") == []

    changed_aliases = ["Grey", "Haven"]
    changed_evidence = {"source": "edit", "nested": {"ids": ["m-2"]}}
    updated = world.update_entity(
        global_entity["id"],
        {"aliases": changed_aliases, "evidence": changed_evidence},
    )
    changed_aliases.append("input changed")
    changed_evidence["nested"]["ids"].append("input changed")
    updated["evidence"]["nested"]["ids"].append("result changed")
    assert world.get_entity(global_entity["id"])["aliases"] == ["Grey", "Haven"]
    assert world.get_entity(global_entity["id"])["evidence"]["nested"]["ids"] == ["m-2"]

    first_read = world.get_note(note["id"])
    second_read = world.get_note(note["id"])
    assert first_read is not second_read
    world.update_note(note["id"], {"title": "Renamed"})
    world.delete_note(note["id"])
    with pytest.raises(KeyError, match=note["id"]):
        world.get_note(note["id"])

    world.delete_entity(other["id"])
    with pytest.raises(KeyError, match=other["id"]):
        world.delete_entity(other["id"])
    assert not hasattr(world, "close")
    with pytest.raises(KeyError):
        world.create_note(session_id="missing", title="No")
    with pytest.raises(ValueError, match="not editable"):
        world.update_entity(global_entity["id"], {"session_id": "s-2"})


def test_direct_world_persists_entities_and_notes_across_handle_reopen(tmp_path):
    path = str(tmp_path / "world-repos.db")
    database = SqliteDatabase(path)
    sessions = SqliteSessionRepo(database)
    world = SqliteWorldRepo(database)
    sessions.create_session("s-1")
    entity = world.create_entity(
        name="Greyhaven",
        aliases=["Haven"],
        evidence={"source": "reopen", "ids": ["m-1"]},
    )
    note = world.create_note(session_id="s-1", title="Camp", content="Original")
    database.close()

    reopened = SqliteDatabase(path)
    try:
        direct_world = SqliteWorldRepo(reopened)
        stored = direct_world.get_entity(entity["id"])
        assert stored["aliases"] == ["Haven"]
        assert stored["evidence"] == {"source": "reopen", "ids": ["m-1"]}
        assert direct_world.get_note(note["id"])["content"] == "Original"
    finally:
        reopened.close()
