import asyncio
import threading

import pytest
from fastapi.testclient import TestClient

from app.config import Settings
from app.factory import create_app
from app.intelligence.client import ChatRequestOptions, ModelOptions
from app.intelligence.tools import monster
from app.reference.rules import Rule
from app.repos import SqliteSessionStore, make_default_repos
from app.services import inference_service as inference_service_module
from app.services.build_services import build_services
from app.services.inference_service import (
    InferenceCancelled,
    InferenceEvent,
    OllamaInferenceService,
)
from app.services.tool_service import ToolService
from app.type_defs import InferenceEventKind, InferenceRole
from tests.fixtures.session_helpers import wait_idle


def make_stub_service(tool_service=None) -> OllamaInferenceService:
    settings = Settings(
        ollama={
            "base_url": "http://127.0.0.1:1",
            "active_model": "stub",
            "timeout_seconds": 1.0,
        },
        llm_models={"models": {"stub": {}}},
    )
    return OllamaInferenceService(settings, tool_service=tool_service)


@pytest.fixture
def store():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"})
    yield store
    store.close()


@pytest.fixture
def service():
    svc = make_stub_service()
    yield svc
    asyncio.run(svc.shutdown())


@pytest.fixture
def profiled_service():
    settings = Settings(
        ollama={
            "active_model": "active",
            "verifier_model": "verifier",
            "keep_alive": "10m",
        },
        llm_models={
            "defaults": {
                "num_ctx": 4096,
                "narration_temperature": 0.8,
                "think": "low",
                "options": {"top_p": 0.9, "seed": 7},
            },
            "models": {
                "active": {
                    "num_ctx": 8192,
                    "narration_temperature": 0.6,
                    "options": {"top_k": 40},
                },
                "verifier": {
                    "adjudication_temperature": 0.0,
                    "think": True,
                    "options": {"top_p": 0.7, "min_p": 0.05},
                },
            },
        },
    )
    svc = OllamaInferenceService(settings)
    yield svc
    asyncio.run(svc.shutdown())


def test_worker_chat_stream_uses_exact_resolved_narration_profile(
    profiled_service, store, monkeypatch
):
    calls = []

    def chat(*args, **kwargs):
        pytest.fail("worker chat bypassed chat_stream")

    def chat_stream(messages, **kwargs):
        calls.append(kwargs)
        return iter(["profiled", " reply"])

    monkeypatch.setattr(profiled_service._client, "chat", chat)
    monkeypatch.setattr(profiled_service._client, "chat_stream", chat_stream)
    subscriber = profiled_service.subscribe("u1")

    assert profiled_service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(profiled_service)

    assert calls == [
        {
            "model": "active",
            "request_options": ChatRequestOptions(
                options=ModelOptions(
                    temperature=0.6,
                    top_p=0.9,
                    top_k=40,
                    num_ctx=8192,
                    seed=7,
                ),
                keep_alive="10m",
                think="low",
            ),
        }
    ]
    assert [event.text for event in subscriber.drain()] == ["profiled", " reply", None]
    assert (
        next(m for m in store.list_messages("s1") if m["role"] == "assistant")["content"]
        == "profiled reply"
    )
    assert (
        profiled_service.resolve_profile(InferenceRole.NARRATION).request_options
        == calls[0]["request_options"]
    )


def test_worker_chat_stream_persists_only_final_reply(service, store, monkeypatch):
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda messages, **kwargs: iter(["Hello", " ", "world"]),
    )
    subscriber = service.subscribe("u1", include_traces=True)

    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    events = subscriber.drain()
    kinds = [event.kind for event in events]
    assert kinds == [
        "trace",
        "token",
        "token",
        "token",
        "trace",
        "done",
    ]
    assert "".join(event.text for event in events if event.kind == "token") == "Hello world"
    reply = next(m for m in store.list_messages("s1") if m["role"] == "assistant")
    assert reply["content"] == "Hello world"
    assert events[-1].reply_id == reply["id"]


def test_cancelled_queued_job_never_calls_ollama(service, store, monkeypatch):
    called = False

    def stream(*args, **kwargs):
        nonlocal called
        called = True
        return iter(["no"])

    monkeypatch.setattr(service._client, "chat_stream", stream)
    subscriber = service.subscribe("u1", include_traces=True)

    assert service.cancel("u1")
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    assert called is False
    assert store.get_message("s1", "u1")["status"] == "cancelled"
    events = subscriber.drain()
    assert events[-1].kind == "cancelled"
    assert all(event.kind != "done" for event in events)


def test_running_cancel_closes_stream_and_persists_no_reply(service, store, monkeypatch):
    class BlockedStream:
        def __init__(self):
            self.closed = False

        def __iter__(self):
            return self

        def __next__(self):
            if not self.closed:
                return "partial"
            raise StopIteration

        def close(self):
            self.closed = True

    stream = BlockedStream()
    monkeypatch.setattr(service._client, "chat_stream", lambda *args, **kwargs: stream)
    subscriber = service.subscribe("u1")
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)

    while "partial" not in [event.text for event in subscriber.drain()]:
        threading.Event().wait(0.01)

    assert service.cancel("u1")
    wait_idle(service)

    assert stream.closed
    assert not any(m["role"] == "assistant" for m in store.list_messages("s1"))
    events = subscriber.drain()
    assert events[-1].kind == "cancelled"
    assert all(event.kind != "done" for event in events)


def test_stream_error_is_terminal_and_worker_survives(service, store, monkeypatch):
    def broken(*args, **kwargs):
        raise RuntimeError("provider echoed secret prompt")

    monkeypatch.setattr(service._client, "chat_stream", broken)
    subscriber = service.subscribe("u1", include_traces=True)
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    events = subscriber.drain()
    assert [event.kind for event in events] == ["trace", "trace", "error"]
    assert store.get_message("s1", "u1")["status"] == "error"
    assert store.get_message("s1", "u1")["meta"]["error"] == "workflow step failed"
    assert events[-1].error == "workflow step failed"
    assert "provider echoed secret prompt" not in str(events)

    store.create_message("s1", "u2", {"role": "user", "content": "again"})
    monkeypatch.setattr(service._client, "chat_stream", lambda *args, **kwargs: iter(["ok"]))
    assert service.enqueue(session_id="s1", message_id="u2", prompt="again", store=store)
    wait_idle(service)
    assert service._worker.is_alive()


def test_multiple_subscribers_share_order_and_terminal_is_final(service, store, monkeypatch):
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda *args, **kwargs: iter(["a", "b"]),
    )
    first = service.subscribe("u1", include_traces=True)
    second = service.subscribe("u1", include_traces=True)
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    expected = ["trace", "token", "token", "trace", "done"]
    assert [event.kind for event in first.drain()] == expected
    assert [event.kind for event in second.drain()] == expected
    assert first.drain() == []


def test_late_subscriber_does_not_replay_debug_events(service):
    service._publish(InferenceEvent(InferenceEventKind.TOKEN, "late", text="partial"))
    service._publish(
        InferenceEvent(
            InferenceEventKind.TRACE,
            "late",
            trace={"state": "running"},
        )
    )
    service._publish(InferenceEvent(InferenceEventKind.CANCELLED, "late"), terminal=True)

    events = service.subscribe("late").drain()

    assert [event.kind for event in events] == ["cancelled"]
    assert not hasattr(service, "_pending_events")
    assert not hasattr(service, "_workflow_events")
    assert not hasattr(service, "workflow_traces")


async def test_subscription_waits_are_woken_by_worker_publication_in_order(service):
    subscriber = service.subscribe("wake")

    first_wait = asyncio.create_task(subscriber.wait())
    await asyncio.sleep(0)
    publisher = threading.Thread(
        target=service._publish,
        args=(InferenceEvent(InferenceEventKind.TOKEN, "wake", text="one"),),
    )
    publisher.start()
    publisher.join()
    assert [event.kind for event in await asyncio.wait_for(first_wait, 1)] == ["token"]

    terminal_wait = asyncio.create_task(subscriber.wait())
    await asyncio.sleep(0)
    publisher = threading.Thread(
        target=service._publish,
        args=(InferenceEvent(InferenceEventKind.DONE, "wake", reply_id="r1"), True),
    )
    publisher.start()
    publisher.join()
    events = await asyncio.wait_for(terminal_wait, 1)

    assert [event.kind for event in events] == ["done"]
    assert events[-1].reply_id == "r1"


async def test_late_wait_and_unsubscribe_release_wakeup(service):
    service._publish(InferenceEvent(InferenceEventKind.TOKEN, "replay", text="pending"))
    service._publish(
        InferenceEvent(InferenceEventKind.ERROR, "replay", error="failed"),
        terminal=True,
    )
    subscriber = service.subscribe("replay")

    events = await subscriber.wait()
    assert [event.kind for event in events] == ["error"]

    waiter = asyncio.create_task(subscriber.wait())
    await asyncio.sleep(0)
    service.unsubscribe("replay", subscriber)

    assert await asyncio.wait_for(waiter, 1) == []
    assert subscriber not in service._subscribers.get("replay", ())


def test_debug_events_are_delivered_only_to_current_subscribers(service):
    before = service.subscribe("live", include_traces=True)
    service._publish(InferenceEvent(InferenceEventKind.TOKEN, "live", text="one"))
    service._publish(
        InferenceEvent(
            InferenceEventKind.TRACE,
            "live",
            trace={"workflow": "plain_chat", "state": "running"},
        )
    )

    assert [(event.kind, event.text, event.trace) for event in before.drain()] == [
        ("token", "one", None),
        ("trace", None, {"workflow": "plain_chat", "state": "running"}),
    ]
    assert service.subscribe("live", include_traces=True).drain() == []


def test_cancellation_at_reply_append_boundary_never_persists_done(service, store, monkeypatch):
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda *args, **kwargs: iter(["reply"]),
    )
    subscriber = service.subscribe("u1", include_traces=True)

    def cancel_during_append(*args, **kwargs):
        service.cancel("u1")
        raise InferenceCancelled()

    monkeypatch.setattr(service, "_append_reply", cancel_during_append)
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    assert not any(m["role"] == "assistant" for m in store.list_messages("s1"))
    assert store.get_message("s1", "u1")["status"] == "cancelled"
    events = subscriber.drain()
    assert events[-1].kind == "cancelled"
    assert all(event.kind != "done" for event in events)


def test_trace_events_precede_terminal_and_are_redacted(service, store, monkeypatch):
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda *args, **kwargs: iter(["private"]),
    )
    subscriber = service.subscribe("u1", include_traces=True)

    assert service.enqueue(session_id="s1", message_id="u1", prompt="secret", store=store)
    wait_idle(service)
    events = subscriber.drain()

    assert events[0].kind == "trace"
    assert events[0].trace["state"] == "running"
    assert "secret" not in str([event.trace for event in events if event.trace])
    assert next(index for index, event in enumerate(events) if event.kind == "done") == (
        len(events) - 1
    )


def test_plain_chat_websocket_sends_trace_before_committed_terminal(service, store, monkeypatch):
    build_started = threading.Event()
    subscribed = threading.Event()
    release = threading.Event()
    calls = []
    original_build_messages = service._build_chat_job_messages
    original_subscribe = service.subscribe

    def stream(messages, **kwargs):
        calls.append(messages)
        yield "ws reply"

    def blocked_build_messages(job, dispatch):
        build_started.set()
        assert release.wait(timeout=2)
        return original_build_messages(job, dispatch)

    def recording_subscribe(message_id, *, include_traces=False):
        subscription = original_subscribe(message_id, include_traces=include_traces)
        subscribed.set()
        return subscription

    monkeypatch.setattr(service._client, "chat_stream", stream)
    monkeypatch.setattr(service, "_build_chat_job_messages", blocked_build_messages)
    monkeypatch.setattr(service, "subscribe", recording_subscribe)
    app = create_app(services={"inference": service, "session": store})

    with TestClient(app) as client:
        with client.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket:
            websocket.receive_json()
            websocket.send_json(
                {
                    "action": "user_message",
                    "text": "private websocket prompt",
                    "client_message_id": "ws-client",
                }
            )
            entry = websocket.receive_json()
            assert build_started.wait(timeout=2)
            assert subscribed.wait(timeout=2)
            release.set()
            terminal_sequence = [
                websocket.receive_json(),
                websocket.receive_json(),
                websocket.receive_json(),
            ]
        assert len(calls) == 1
        assert [event["type"] for event in terminal_sequence] == [
            "token",
            "entry",
            "done",
        ]
        reply_entry = terminal_sequence[1]
        assert [trace["state"] for trace in reply_entry["traces"]] == [
            "running",
            "succeeded",
        ]
        assert "private websocket prompt" not in str(reply_entry["traces"])
        done = terminal_sequence[-1]
        user_id = entry["entry"]["id"]
        reply = store.get_message("s1", done["reply_id"])
        assert store.get_message("s1", user_id)["status"] == "completed"
        assert reply["content"] == "ws reply"
        assert reply["meta"] == {"reply_to": user_id, "kind": "admin"}


def test_production_websocket_delivers_live_trace_for_migrated_tool(monkeypatch):
    repos = make_default_repos()
    store = repos["session"]
    store.create_session("s1")
    services = build_services(repos, enable_tool_discovery=True)
    service = services["inference"]
    prompt_started = threading.Event()
    release_prompt = threading.Event()
    subscribed = threading.Event()
    original_build_prompt = monster.build_monster_prompt
    original_subscribe = service.subscribe

    def blocked_prompt(text):
        prompt_started.set()
        assert release_prompt.wait(timeout=2)
        return original_build_prompt(text)

    def recording_subscribe(message_id, *, include_traces=False):
        subscription = original_subscribe(message_id, include_traces=include_traces)
        subscribed.set()
        return subscription

    monkeypatch.setattr(monster, "build_monster_prompt", blocked_prompt)
    monkeypatch.setattr(service, "subscribe", recording_subscribe)
    monkeypatch.setattr(service._client, "chat", lambda messages, **kwargs: "tool reply")
    app = create_app(services=services)

    def release_after_subscribe():
        if subscribed.wait(timeout=2):
            release_prompt.set()

    releaser = threading.Thread(target=release_after_subscribe)
    with (
        TestClient(app) as client,
        client.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket,
    ):
        websocket.receive_json()
        websocket.send_json({"action": "user_message", "text": "/monster Zorbax"})
        user = websocket.receive_json()["entry"]
        assert prompt_started.wait(timeout=2)
        releaser.start()
        token = websocket.receive_json()
        reply = websocket.receive_json()
        done = websocket.receive_json()
        completed_status = store.get_message("s1", user["id"])["status"]

    releaser.join(timeout=2)
    assert subscribed.is_set()
    assert token == {"type": "token", "message_id": user["id"], "content": "tool reply"}
    assert [trace["state"] for trace in reply["traces"]] == ["running", "succeeded"]
    assert reply["entry"]["content"] == "tool reply"
    assert done["type"] == "done"
    assert completed_status == "completed"


def test_rules_websocket_delivers_registered_workflow_trace_before_terminal(monkeypatch):
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    tools = ToolService(
        default_context={"reference": {"rules": []}},
        discover_on_init=True,
    )
    service = make_stub_service(tool_service=tools)
    tools.default_context["inference"] = service
    workflow_started = threading.Event()
    release_workflow = threading.Event()
    subscribed = threading.Event()
    original_resolve = inference_service_module.resolve_workflow
    original_subscribe = service.subscribe

    def blocked_resolve(submission):
        if submission.workflow == "rules_training_fallback":
            workflow_started.set()
            assert release_workflow.wait(timeout=2)
        return original_resolve(submission)

    def recording_subscribe(message_id, *, include_traces=False):
        subscription = original_subscribe(message_id, include_traces=include_traces)
        subscribed.set()
        return subscription

    monkeypatch.setattr(inference_service_module, "resolve_workflow", blocked_resolve)
    monkeypatch.setattr(service, "subscribe", recording_subscribe)
    monkeypatch.setattr(service._client, "chat", lambda messages, **kwargs: "streamed rules")
    app = create_app(services={"inference": service, "session": store, "tool": tools})

    def release_after_subscribe():
        if subscribed.wait(timeout=2):
            release_workflow.set()

    releaser = threading.Thread(target=release_after_subscribe)
    try:
        with (
            TestClient(app) as client,
            client.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket,
        ):
            websocket.receive_json()
            websocket.send_json(
                {
                    "action": "user_message",
                    "text": "/rules an uncatalogued rule",
                }
            )
            user = websocket.receive_json()["entry"]
            assert workflow_started.wait(timeout=2)
            releaser.start()
            token = websocket.receive_json()
            reply = websocket.receive_json()
            done = websocket.receive_json()
    finally:
        release_workflow.set()
        releaser.join(timeout=2)
        asyncio.run(service.shutdown())
        store.close()

    assert token == {
        "type": "token",
        "message_id": user["id"],
        "content": "streamed rules",
    }
    assert [trace["state"] for trace in reply["traces"]] == [
        "running",
        "succeeded",
    ]
    assert done == {"type": "done", "message_id": user["id"], "reply_id": reply["entry"]["id"]}
    assert subscribed.is_set()


def test_rules_websocket_expansion_orders_final_token_entry_and_done(monkeypatch):
    description = "A target with half cover gains a +2 bonus to AC."
    rule = Rule(
        id="cover",
        name="Cover",
        edition="5.5e",
        source="5e 2024 Rules",
        publisher="Wizards of the Coast",
        third_party=False,
        source_key="srd-2024_cover",
        description=description,
    )
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    tools = ToolService(
        default_context={"reference": {"rules": [rule]}},
        discover_on_init=True,
    )
    service = make_stub_service(tool_service=tools)
    tools.default_context["inference"] = service
    expansion_started = threading.Event()
    release_expansion = threading.Event()
    subscribed = threading.Event()
    original_subscribe = service.subscribe

    def chat(messages, **kwargs):
        prompt = messages[0]["content"]
        if "rules parser" in prompt:
            expansion_started.set()
            assert release_expansion.wait(timeout=2)
            return "cover"
        return "websocket rules answer"

    def recording_subscribe(message_id, *, include_traces=False):
        subscription = original_subscribe(message_id, include_traces=include_traces)
        subscribed.set()
        return subscription

    monkeypatch.setattr(service._client, "chat", chat)
    monkeypatch.setattr(service, "subscribe", recording_subscribe)
    app = create_app(services={"inference": service, "session": store, "tool": tools})

    try:
        with (
            TestClient(app) as client,
            client.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket,
        ):
            websocket.receive_json()
            websocket.send_json(
                {
                    "action": "user_message",
                    "text": "/rules Can I shelter behind a wall?",
                }
            )
            user = websocket.receive_json()["entry"]
            assert expansion_started.wait(timeout=2)
            assert subscribed.wait(timeout=2)
            release_expansion.set()
            token = websocket.receive_json()
            reply = websocket.receive_json()
            done = websocket.receive_json()
    finally:
        release_expansion.set()
        asyncio.run(service.shutdown())
        store.close()

    assert token == {
        "type": "token",
        "message_id": user["id"],
        "content": "websocket rules answer",
    }
    assert [trace["step"] for trace in reply["traces"]] == [
        "rules.query_expansion",
        "rules.query_expansion",
        "plain_chat.generate",
        "plain_chat.generate",
    ]
    assert [trace["state"] for trace in reply["traces"]] == [
        "running",
        "succeeded",
        "running",
        "succeeded",
    ]
    assert reply["entry"]["content"] == "websocket rules answer"
    assert reply["entry"]["meta"] == {
        "tool": "rules",
        "source": "rules",
        "rule_ids": ["cover"],
        "reply_to": user["id"],
        "kind": "admin",
    }
    assert done == {"type": "done", "message_id": user["id"], "reply_id": reply["entry"]["id"]}


def test_cancellation_terminal_waits_for_durable_cancelled_status(service, store, monkeypatch):
    started = threading.Event()

    def stream(*args, **kwargs):
        started.set()
        while True:
            yield "partial"

    monkeypatch.setattr(service._client, "chat_stream", stream)
    subscriber = service.subscribe("u1", include_traces=True)
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    assert started.wait(timeout=1)
    assert service.cancel("u1")
    wait_idle(service)

    events = subscriber.drain()
    assert events[-1].kind == "cancelled"
    assert store.get_message("s1", "u1")["status"] == "cancelled"


def test_cancellation_store_failure_is_durable_and_worker_survives(service, store, monkeypatch):
    original = store.update_message_status
    cancellation_failed = False

    def fail_cancel_once(session_id, message_id, status, meta=None):
        nonlocal cancellation_failed
        if status == "cancelled" and not cancellation_failed:
            cancellation_failed = True
            raise RuntimeError("cancellation store down")
        return original(session_id, message_id, status, meta)

    monkeypatch.setattr(store, "update_message_status", fail_cancel_once)
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda *args, **kwargs: iter(["reply"]),
    )
    service.cancel("u1")
    subscriber = service.subscribe("u1")

    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    assert store.get_message("s1", "u1")["status"] == "error"
    assert store.get_message("s1", "u1")["meta"]["error"] == "workflow step failed"
    assert not any(message["role"] == "assistant" for message in store.list_messages("s1"))
    assert [event.kind for event in subscriber.drain()] == ["error"]
    assert service._worker.is_alive()


def test_terminal_event_retention_is_bounded(service):
    for index in range(150):
        service._publish(
            type(
                "TerminalEvent",
                (),
                {
                    "kind": "done",
                    "message_id": f"m{index}",
                    "reply_id": f"r{index}",
                    "text": None,
                    "error": None,
                },
            )(),
            terminal=True,
        )

    assert len(service._terminal_events) <= service.MAX_TERMINAL_EVENTS


def test_shutdown_closes_client_idempotently(service, monkeypatch):
    close_count = 0

    def close():
        nonlocal close_count
        close_count += 1

    monkeypatch.setattr(service._client, "close", close)

    asyncio.run(service.shutdown())
    asyncio.run(service.shutdown())

    assert close_count == 1
    assert not service._worker.is_alive()


def test_shutdown_closes_active_stream_before_worker_exit(service, store, monkeypatch):
    release = threading.Event()

    class BlockingStream:
        def __init__(self):
            self.first = True
            self.closed = False

        def __iter__(self):
            return self

        def __next__(self):
            if self.first:
                self.first = False
                return "partial"
            release.wait(2.0)
            raise StopIteration

        def close(self):
            self.closed = True
            release.set()

    stream = BlockingStream()
    monkeypatch.setattr(service._client, "chat_stream", lambda *args, **kwargs: stream)
    subscriber = service.subscribe("u1")
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    while "partial" not in [event.text for event in subscriber.drain()]:
        threading.Event().wait(0.01)

    asyncio.run(service.shutdown())

    assert stream.closed
    assert not service._worker.is_alive()
