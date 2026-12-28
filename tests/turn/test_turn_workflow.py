import asyncio

import pytest

from app.intelligence.tools import narrate
from app.repos import SqliteSessionStore
from app.services.inference_lifecycle import classify_job_dispatch
from app.services.inference_service import InferenceJob
from app.services.tool_sdk_adapters import build_tool_services
from tests.fixtures.session_helpers import make_stub_service


class NarrateTools:
    def build_tool_guide(self):
        return None

    def list_tools(self):
        return ["narrate"]

    def invoke(self, name, args, context):
        assert name == "narrate"
        return narrate.run(args, {**context, "services": build_tool_services(context)})


class LastTurnStore:
    def __init__(self):
        self.saved = []
        self.created = []

    def list_committed_turns(self, session_id):
        return [
            {
                "id": "turn-1",
                "identity": "turn-1",
                "committed_at": "2026-12-13T00:00:00Z",
                "turn": {"outcomes": []},
            }
        ]

    def get_character(self, session_id):
        return None

    def get_encounter(self, session_id):
        return None

    def list_messages(self, session_id):
        return []

    def save_committed_turn_display(self, *args, **kwargs):
        self.saved.append((args, kwargs))

    def create_message(self, session_id, message_id, payload, status="queued"):
        self.created.append((session_id, message_id, payload, status))


def _job(store, message_id="m-1"):
    store.create_session("s-1")
    store.create_message(
        "s-1",
        message_id,
        {"role": "user", "content": "/narrate the lantern gutters"},
    )
    return InferenceJob(
        session_id="s-1",
        message_id=message_id,
        prompt="/narrate the lantern gutters",
        store=store,
    )


def _dispatch():
    return classify_job_dispatch(
        "narrate",
        "the lantern gutters",
        frozenset({"narrate"}),
    )


def test_complex_narration_commits_one_complete_reply(monkeypatch):
    service = make_stub_service(tool_service=NarrateTools())
    store = SqliteSessionStore(":memory:")
    job = _job(store)
    original_commit = store.commit_inference_reply
    commits = []

    def commit(*args, **kwargs):
        result = original_commit(*args, **kwargs)
        commits.append(result)
        return result

    monkeypatch.setattr(store, "commit_inference_reply", commit)
    monkeypatch.setattr(
        service._client,
        "chat",
        lambda messages, **kwargs: '```json\n{"narration":"The lantern gutters."}\n```',
    )
    try:
        reply_id, text = service._execute_tool_job(
            job,
            _dispatch(),
        )
    finally:
        asyncio.run(service.shutdown())
        store.close()

    assert text == "The lantern gutters."
    assert len(commits) == 1
    assert commits[0]["id"] == reply_id


def test_complex_commit_failure_leaves_no_partial_reply(monkeypatch):
    service = make_stub_service(tool_service=NarrateTools())
    store = SqliteSessionStore(":memory:")
    job = _job(store)
    attempts = []

    def fail_commit(*args, **kwargs):
        attempts.append((args, kwargs))
        raise OSError("reply commit failed")

    monkeypatch.setattr(store, "commit_inference_reply", fail_commit)
    monkeypatch.setattr(
        service._client,
        "chat",
        lambda messages, **kwargs: '```json\n{"narration":"Do not persist."}\n```',
    )
    try:
        with pytest.raises(OSError, match="reply commit failed"):
            service._execute_tool_job(
                job,
                _dispatch(),
            )
    finally:
        asyncio.run(service.shutdown())

    rows = store.list_messages("s-1")
    store.close()
    assert len(attempts) == 1
    assert [row["role"] for row in rows] == ["user"]
    assert all(not (row.get("meta") or {}).get("reply_to") for row in rows)


def test_cancelled_complex_narration_has_no_partial_reply(monkeypatch):
    service = make_stub_service(tool_service=NarrateTools())
    store = SqliteSessionStore(":memory:")
    job = _job(store)

    def chat(messages, **kwargs):
        assert service.cancel(job.message_id) is True
        return '```json\n{"narration":"This must not commit."}\n```'

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        with pytest.raises(RuntimeError):
            service._execute_tool_job(
                job,
                _dispatch(),
            )
    finally:
        asyncio.run(service.shutdown())

    rows = store.list_messages("s-1")
    store.close()
    assert [row["role"] for row in rows] == ["user"]


def test_cancelled_last_turn_narration_writes_no_display_failure(monkeypatch):
    service = make_stub_service()
    store = LastTurnStore()
    calls = 0

    def chat(messages, **kwargs):
        nonlocal calls
        calls += 1
        if calls == 1:
            return (
                '{"outcome":"success","reason":"The action succeeds.",'
                '"targets":[],"consequences":[],"notes":null}'
            )
        assert service.cancel("last-turn-message") is True
        return '```json\n{"narration":"This must not commit."}\n```'

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        with pytest.raises(RuntimeError):
            ctx = {
                "store": store,
                "session_id": "s-1",
                "inference": service,
                "message_id": "last-turn-message",
            }
            narrate.run(
                "last-turn",
                {**ctx, "services": build_tool_services(ctx)},
            )
    finally:
        asyncio.run(service.shutdown())

    assert calls == 2
    assert store.saved == []
    assert store.created == []
