import asyncio
import threading

import pytest

from app.services.inference_service import InferenceCancelled, InferenceEvent
from app.services.repos import SqliteSessionStore
from app.type_defs import InferenceEventKind
from tests.session_helpers import make_stub_service, wait_idle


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


def test_worker_chat_stream_persists_only_final_reply(service, store, monkeypatch):
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda messages, **kwargs: iter(["Hello", " ", "world"]),
    )
    subscriber = service.subscribe("u1")

    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    events = subscriber.drain()
    kinds = [event.kind for event in events]
    assert kinds == ["token", "token", "token", "done"]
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
    subscriber = service.subscribe("u1")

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
        raise RuntimeError("stream down")

    monkeypatch.setattr(service._client, "chat_stream", broken)
    subscriber = service.subscribe("u1")
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    events = subscriber.drain()
    assert [event.kind for event in events] == ["error"]
    assert store.get_message("s1", "u1")["status"] == "error"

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
    first = service.subscribe("u1")
    second = service.subscribe("u1")
    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    assert [event.kind for event in first.drain()] == ["token", "token", "done"]
    assert [event.kind for event in second.drain()] == ["token", "token", "done"]
    assert first.drain() == []


def test_late_subscriber_replays_tokens_before_terminal(service):
    service._publish(InferenceEvent(InferenceEventKind.TOKEN, "late", text="partial"))
    service._publish(InferenceEvent(InferenceEventKind.CANCELLED, "late"), terminal=True)

    events = service.subscribe("late").drain()

    assert [event.kind for event in events] == ["token", "cancelled"]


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
    assert [event.kind for event in events] == ["token", "error"]

    waiter = asyncio.create_task(subscriber.wait())
    await asyncio.sleep(0)
    service.unsubscribe("replay", subscriber)

    assert await asyncio.wait_for(waiter, 1) == []
    assert subscriber not in service._subscribers.get("replay", ())


def test_cancellation_at_reply_append_boundary_never_persists_done(service, store, monkeypatch):
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda *args, **kwargs: iter(["reply"]),
    )
    subscriber = service.subscribe("u1")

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
