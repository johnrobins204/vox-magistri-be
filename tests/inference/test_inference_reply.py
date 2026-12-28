import asyncio
import logging
import threading

import pytest
from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.rules import Rule
from app.repos import SqliteSessionStore
from app.services.tool_service import ToolService
from tests.fixtures.session_helpers import AUTH, make_stub_service, wait_idle


class _SpyStore(SqliteSessionStore):
    """Records every update_message_status call as (session_id, message_id, status, meta)."""

    def __init__(self):
        super().__init__(":memory:")
        self.calls: list[tuple] = []

    def update_message_status(self, session_id, message_id, status, meta=None):
        self.calls.append((session_id, message_id, status, meta))
        super().update_message_status(session_id, message_id, status, meta=meta)


@pytest.fixture
def svc():
    service = make_stub_service()
    yield service
    asyncio.run(service.shutdown())


@pytest.fixture
def store():
    s = _SpyStore()
    s.create_session("s1")
    s.create_message("s1", "u1", {"role": "user", "content": "hello"})
    yield s
    s.close()


def test_reply_is_new_assistant_message(svc, store, monkeypatch):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    msgs = store.list_messages("s1")
    assert len(msgs) == 2
    assert msgs[0]["id"] == "u1"
    assert msgs[1]["role"] == "assistant"
    assert msgs[1]["content"] == "stub reply"
    assert msgs[1]["id"] != "u1"
    assert msgs[1]["meta"]["reply_to"] == "u1"


def test_user_message_not_modified(svc, store, monkeypatch):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    user = next(m for m in store.list_messages("s1") if m["id"] == "u1")
    assert user["role"] == "user"
    assert user["content"] == "hello"
    assert user["status"] == "completed"


def test_reply_message_is_completed_and_unlinked(svc, store, monkeypatch):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    reply = store.list_messages("s1")[1]
    assert reply["status"] == "completed"
    assert reply["client_message_id"] is None
    assert reply["meta"] == {"reply_to": "u1", "kind": "admin"}


def test_error_path_preserves_user_message(svc, store, monkeypatch):
    def boom(messages, **kw):
        raise RuntimeError("provider echoed secret prompt")

    monkeypatch.setattr(svc._client, "chat", boom)
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    msgs = store.list_messages("s1")
    assert len(msgs) == 1
    assert msgs[0]["role"] == "user"
    assert msgs[0]["content"] == "hello"
    assert msgs[0]["status"] == "error"
    assert msgs[0]["meta"]["error"] == "workflow step failed"


def test_cancel_before_start_preserved(svc, store, monkeypatch):
    def fail_if_called(messages, **kw):
        raise AssertionError("chat must not be called for a cancelled job")

    monkeypatch.setattr(svc._client, "chat", fail_if_called)
    svc.cancel("u1")
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    msgs = store.list_messages("s1")
    assert len(msgs) == 1
    assert msgs[0]["status"] == "cancelled"
    assert msgs[0]["role"] == "user"
    assert msgs[0]["content"] == "hello"


def test_status_and_messages_endpoints_after_reply(svc, store, monkeypatch):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    app = create_app(services={"inference": svc, "session": store})
    headers = AUTH

    with TestClient(app) as c:
        svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
        wait_idle(svc)

        status_resp = c.get("/api/v1/sessions/s1/messages/u1/status", headers=headers)
        assert status_resp.status_code == 200
        body = status_resp.json()
        assert body["message_id"] == "u1"
        assert body["status"] == "completed"

        list_resp = c.get("/api/v1/sessions/s1/messages", headers=headers)
        assert list_resp.status_code == 200
        body = list_resp.json()
        assert body["next_cursor"] is None
        assert body["total"] == 2
        items = body["messages"]
        assert len(items) == 2
        assert items[1]["role"] == "assistant"
        assert items[1]["meta"]["reply_to"] == "u1"


def test_worker_commit_writes_reply_and_source_completed_once(svc, store, monkeypatch):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    u1_calls = [c for c in store.calls if c[1] == "u1"]
    assert [c[2] for c in u1_calls] == ["queued", "running"]
    for _, _, _, meta in u1_calls:
        assert meta["updated_by"] == "inference_worker"

    reply = store.list_messages("s1")[1]
    assert reply["role"] == "assistant"
    assert reply["meta"] == {"reply_to": "u1", "kind": "admin"}

    user = next(m for m in store.list_messages("s1") if m["id"] == "u1")
    assert user["status"] == "completed"
    assert user["meta"]["updated_by"] == "inference_worker"


def test_atomic_reply_commit_rolls_back_on_injected_failure(svc, store, monkeypatch):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    with store._db.transaction() as conn:
        conn.execute(
            "CREATE TRIGGER fail_source_completion "
            "BEFORE UPDATE OF status ON messages WHEN NEW.status = 'completed' "
            "AND NEW.role = 'user' "
            "BEGIN SELECT RAISE(ABORT, 'injected completion failure'); END"
        )

    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    assert [message["role"] for message in store.list_messages("s1")] == ["user"]
    assert store.get_message("s1", "u1")["status"] == "error"


def test_error_status_and_meta_written_in_one_call(svc, store, monkeypatch):
    def boom(messages, **kw):
        raise RuntimeError("provider echoed secret prompt")

    monkeypatch.setattr(svc._client, "chat", boom)
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    u1_calls = [c for c in store.calls if c[1] == "u1"]
    error_calls = [c for c in u1_calls if c[2] == "error"]
    assert len(error_calls) == 1
    _, _, _, meta = error_calls[0]
    assert meta["error"] == "workflow step failed"
    assert meta["updated_by"] == "inference_worker"
    assert u1_calls[-1] is error_calls[0]
    assert not hasattr(svc, "_update_message_meta")

    user = next(m for m in store.list_messages("s1") if m["id"] == "u1")
    assert user["status"] == "error"
    assert user["meta"]["error"] == "workflow step failed"


def test_store_write_failure_is_reported_as_error(svc, store, monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("store down")

    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))
    monkeypatch.setattr(store, "commit_inference_reply", boom)
    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    msgs = store.list_messages("s1")
    assert len(msgs) == 1
    assert msgs[0]["role"] == "user"
    assert msgs[0]["content"] == "hello"
    assert msgs[0]["status"] == "error"
    assert msgs[0]["meta"]["error"] == "workflow step failed"


def test_append_reply_adds_completed_assistant_message(svc, store):
    reply_id = svc._append_reply(store, "s1", "u1", "stub reply")

    msgs = store.list_messages("s1")
    assert len(msgs) == 2
    assert msgs[0]["id"] == "u1"
    assert msgs[0]["role"] == "user"
    assert msgs[0]["content"] == "hello"
    reply = msgs[1]
    assert isinstance(reply_id, str)
    assert reply["id"] == reply_id != "u1"
    assert reply["role"] == "assistant"
    assert reply["content"] == "stub reply"
    assert reply["status"] == "completed"
    assert reply["client_message_id"] is None
    assert reply["meta"] == {"reply_to": "u1"}


def test_append_reply_propagates_store_errors(svc, store, monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("store down")

    monkeypatch.setattr(store, "commit_inference_reply", boom)

    with pytest.raises(RuntimeError, match="store down"):
        svc._append_reply(store, "s1", "u1", "stub reply")
    assert len(store.list_messages("s1")) == 1


def test_unknown_message_write_is_logged_and_worker_survives(svc, store, monkeypatch, caplog):
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"]))

    with caplog.at_level(logging.ERROR):
        svc.enqueue(session_id="s1", message_id="ghost", prompt="hi", store=store)
        wait_idle(svc)

    assert any(
        r.levelno == logging.ERROR and r.getMessage() == "update_message_status failed"
        for r in caplog.records
    )
    assert svc._worker.is_alive()

    svc.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(svc)

    user = next(m for m in store.list_messages("s1") if m["id"] == "u1")
    assert user["status"] == "completed"


def test_plain_chat_rest_path_uses_workflow_once_and_publishes_live_traces(svc, store, monkeypatch):
    calls = []
    prompt_started = threading.Event()
    release_prompt = threading.Event()
    original_build_messages = svc._build_chat_job_messages

    def stream(messages, **kwargs):
        calls.append(messages)
        yield "workflow reply"

    def blocked_build_messages(job, dispatch):
        prompt_started.set()
        assert release_prompt.wait(timeout=2)
        return original_build_messages(job, dispatch)

    monkeypatch.setattr(svc._client, "chat_stream", stream)
    monkeypatch.setattr(svc, "_build_chat_job_messages", blocked_build_messages)
    app = create_app(services={"inference": svc, "session": store})

    with TestClient(app) as c:
        response = c.post(
            "/api/v1/sessions/s1/messages",
            headers=AUTH,
            json={"content": "hello"},
        )
        assert response.status_code == 202
        user_id = response.json()["message_id"]
        assert prompt_started.wait(timeout=1)
        subscription = svc.subscribe(user_id, include_traces=True)
        release_prompt.set()
        wait_idle(svc)
        assert len(calls) == 1
        reply = next(m for m in store.list_messages("s1") if m.get("role") == "assistant")
        assert reply["content"] == "workflow reply"
        assert reply["meta"]["reply_to"] == user_id
        events = subscription.drain()
        assert [event.kind for event in events] == ["trace", "token", "trace", "done"]
        assert all(event.trace["workflow"] == "plain_chat" for event in events if event.trace)
        assert all("hello" not in str(event.trace) for event in events if event.trace)


def test_plain_chat_websocket_proves_trace_then_committed_terminal(svc, store, monkeypatch):
    calls = []
    build_started = threading.Event()
    release_build = threading.Event()
    subscribed = threading.Event()
    original_build_messages = svc._build_chat_job_messages
    original_subscribe = svc.subscribe

    def stream(messages, **kwargs):
        calls.append(messages)
        yield "websocket reply"

    def blocked_build_messages(job, dispatch):
        build_started.set()
        assert release_build.wait(timeout=2)
        return original_build_messages(job, dispatch)

    def recording_subscribe(message_id, *, include_traces=False):
        subscription = original_subscribe(message_id, include_traces=include_traces)
        subscribed.set()
        return subscription

    monkeypatch.setattr(svc._client, "chat_stream", stream)
    monkeypatch.setattr(svc, "_build_chat_job_messages", blocked_build_messages)
    monkeypatch.setattr(svc, "subscribe", recording_subscribe)
    app = create_app(services={"inference": svc, "session": store})

    def release_after_subscribe():
        if subscribed.wait(timeout=2):
            release_build.set()

    with TestClient(app) as c:
        with c.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket:
            websocket.receive_json()
            websocket.send_json(
                {
                    "action": "user_message",
                    "text": "secret prompt",
                    "client_message_id": "websocket-client",
                }
            )
            user_event = websocket.receive_json()
            user_id = user_event["entry"]["id"]
            assert build_started.wait(timeout=2)
            releaser = threading.Thread(target=release_after_subscribe)
            releaser.start()
            token = websocket.receive_json()
            reply_event = websocket.receive_json()
            done = websocket.receive_json()

        assert len(calls) == 1
        assert token == {
            "type": "token",
            "message_id": user_id,
            "content": "websocket reply",
        }
        assert [trace["state"] for trace in reply_event["traces"]] == [
            "running",
            "succeeded",
        ]
        assert "secret prompt" not in str(reply_event["traces"])
        assert done["reply_id"] is not None
        user = store.get_message("s1", user_id)
        reply = next(
            message for message in store.list_messages("s1") if message["role"] == "assistant"
        )
        assert user["status"] == "completed"
        assert reply["id"] == done["reply_id"]
        assert reply["meta"] == {"reply_to": user_id, "kind": "admin"}
    releaser.join(timeout=2)


def test_plain_chat_late_websocket_attachment_reads_durable_state(svc, store, monkeypatch):
    monkeypatch.setattr(
        svc._client,
        "chat_stream",
        lambda *args, **kwargs: iter(["late reply"]),
    )
    app = create_app(services={"inference": svc, "session": store})

    with TestClient(app) as c:
        submitted = c.post(
            "/api/v1/sessions/s1/messages",
            headers=AUTH,
            json={"content": "late prompt", "client_message_id": "late-client"},
        )
        user_id = submitted.json()["message_id"]
        wait_idle(svc)
        committed = store.get_message("s1", user_id)
        reply = next(
            message for message in store.list_messages("s1") if message["role"] == "assistant"
        )

        with c.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket:
            snapshot = websocket.receive_json()

    assert committed["status"] == "completed"
    assert reply["meta"]["reply_to"] == user_id
    assert snapshot["type"] == "snapshot"
    assert [entry["id"] for entry in snapshot["entries"]] == ["u1", user_id, reply["id"]]


def test_rules_training_fallback_uses_production_workflow_and_commits_metadata(store, monkeypatch):
    tools = ToolService(
        default_context={"reference": {"rules": []}},
        discover_on_init=True,
    )
    service = make_stub_service(tool_service=tools)
    tools.default_context["inference"] = service
    subscriber = service.subscribe("u1", include_traces=True)
    monkeypatch.setattr(service._client, "chat", lambda messages, **kwargs: "rules answer")

    try:
        assert service.enqueue(
            session_id="s1",
            message_id="u1",
            prompt="/rules an uncatalogued rule",
            store=store,
        )
        wait_idle(service)
        events = subscriber.drain()
    finally:
        asyncio.run(service.shutdown())

    reply = store.list_messages("s1")[-1]
    assert reply["content"] == "rules answer\n\nNot checked against the SRD rules text."
    assert reply["meta"] == {
        "tool": "rules",
        "source": "training",
        "rule_ids": [],
        "reply_to": "u1",
        "kind": "admin",
    }
    assert [event.kind for event in events] == ["trace", "token", "trace", "done"]
    assert [event.trace["step"] for event in events if event.trace] == [
        "rules.training_fallback",
        "rules.training_fallback",
    ]
    assert events[-1].kind == "done"


def _production_rule(rule_id: str, name: str, description: str) -> Rule:
    return Rule(
        id=rule_id,
        name=name,
        edition="5.5e",
        source="5e 2024 Rules",
        publisher="Wizards of the Coast",
        third_party=False,
        source_key=f"srd-2024_{rule_id}",
        description=description,
    )


def test_rules_deterministic_hit_uses_production_workflow_and_persists_metadata(store, monkeypatch):
    description = (
        "When a creature you can see leaves your reach, you may use your reaction "
        "to make a melee attack."
    )
    tools = ToolService(
        default_context={
            "reference": {
                "rules": [
                    _production_rule("opportunity-attacks", "Opportunity Attacks", description)
                ]
            }
        },
        discover_on_init=True,
    )
    service = make_stub_service(tool_service=tools)
    tools.default_context["inference"] = service
    provider_calls = []

    def chat(messages, **kwargs):
        provider_calls.append(messages)
        return "deterministic answer"

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        assert service.enqueue(
            session_id="s1",
            message_id="u1",
            prompt="/rules Opportunity Attacks",
            store=store,
        )
        wait_idle(service)
    finally:
        asyncio.run(service.shutdown())

    reply = store.list_messages("s1")[-1]
    assert len(provider_calls) == 1
    assert reply["content"] == "deterministic answer"
    assert reply["meta"] == {
        "tool": "rules",
        "source": "rules",
        "rule_ids": ["opportunity-attacks"],
        "reply_to": "u1",
        "kind": "admin",
    }
    assert store.get_message("s1", "u1")["status"] == "completed"


def test_rules_expansion_uses_production_workflows_and_persists_source_metadata(store, monkeypatch):
    description = "A target with half cover gains a +2 bonus to AC."
    tools = ToolService(
        default_context={"reference": {"rules": [_production_rule("cover", "Cover", description)]}},
        discover_on_init=True,
    )
    service = make_stub_service(tool_service=tools)
    tools.default_context["inference"] = service
    subscriber = service.subscribe("u1", include_traces=True)
    provider_prompts = []

    def chat(messages, **kwargs):
        prompt = messages[0]["content"]
        provider_prompts.append(prompt)
        if "rules parser" in prompt:
            return "cover"
        return "expanded answer"

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        assert service.enqueue(
            session_id="s1",
            message_id="u1",
            prompt="/rules Can I shelter behind a wall?",
            store=store,
        )
        wait_idle(service)
        events = subscriber.drain()
    finally:
        asyncio.run(service.shutdown())

    reply = store.list_messages("s1")[-1]
    assert len(provider_prompts) == 2
    assert reply["content"] == "expanded answer"
    assert reply["meta"] == {
        "tool": "rules",
        "source": "rules",
        "rule_ids": ["cover"],
        "reply_to": "u1",
        "kind": "admin",
    }
    assert [event.kind for event in events] == [
        "trace",
        "trace",
        "trace",
        "token",
        "trace",
        "done",
    ]
    assert [event.trace["step"] for event in events if event.trace] == [
        "rules.query_expansion",
        "rules.query_expansion",
        "plain_chat.generate",
        "plain_chat.generate",
    ]
