import asyncio

import pytest
from fastapi.testclient import TestClient

from app.api.v1.session import stream_message
from app.factory import create_app
from app.services.inference_service import InferenceEvent
from app.services.repos import SqliteSessionStore
from app.type_defs import InferenceEventKind
from tests.session_helpers import AUTH, make_stub_service


def test_sse_stream_forwards_events_and_terminal():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"})
    service = make_stub_service()
    try:
        service._publish(
            InferenceEvent(InferenceEventKind.DONE, "u1", reply_id="r1"),
            terminal=True,
        )

        app = create_app(services={"inference": service, "session": store})
        with TestClient(app) as client:
            response = client.get(
                "/api/v1/sessions/s1/messages/u1/stream",
                headers=AUTH,
            )
            assert response.headers["content-type"].startswith("text/event-stream")
            assert "event: done" in response.text
            assert '"reply_id":"r1"' in response.text
    finally:
        asyncio.run(service.shutdown())
        store.close()


def test_cancel_rest_adapter_validates_ids_and_delegates():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"}, status="running")
    service = make_stub_service()
    try:
        app = create_app(services={"inference": service, "session": store})
        with TestClient(app) as client:
            missing = client.post(
                "/api/v1/sessions/missing/messages/u1/cancel",
                headers=AUTH,
            )
            assert missing.status_code == 404
            response = client.post(
                "/api/v1/sessions/s1/messages/u1/cancel",
                headers=AUTH,
            )
            assert response.status_code == 200
            assert response.json()["cancelled"] is True
    finally:
        asyncio.run(service.shutdown())
        store.close()


def test_late_terminal_stream_does_not_replay_tokens():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"}, status="completed")
    service = make_stub_service()
    try:
        app = create_app(services={"inference": service, "session": store})
        with TestClient(app) as client:
            response = client.get(
                "/api/v1/sessions/s1/messages/u1/stream",
                headers=AUTH,
            )
            assert "event: done" in response.text
            assert "event: token" not in response.text
    finally:
        asyncio.run(service.shutdown())
        store.close()


def test_running_rest_cancel_stays_cancelled_before_terminal():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"}, status="running")
    service = make_stub_service()
    try:
        service._active_streams["u1"] = type(
            "Stream",
            (),
            {"close": lambda self: setattr(self, "closed", True)},
        )()
        app = create_app(services={"inference": service, "session": store})
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/sessions/s1/messages/u1/cancel",
                headers=AUTH,
            )
            assert response.status_code == 200
            terminal = client.get(
                "/api/v1/sessions/s1/messages/u1/stream",
                headers=AUTH,
            )
            assert "event: cancelled" in terminal.text
            assert "event: done" not in terminal.text
    finally:
        asyncio.run(service.shutdown())
        store.close()


async def test_running_sse_uses_subscription_wakeup_without_sleep(monkeypatch):
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"}, status="running")
    service = make_stub_service()
    real_sleep = asyncio.sleep

    async def fail_sleep(*args, **kwargs):
        raise AssertionError("streaming must not poll with asyncio.sleep")

    monkeypatch.setattr(asyncio, "sleep", fail_sleep)
    response = await stream_message("s1", "u1", store, service)
    iterator = response.body_iterator
    first_chunk = asyncio.create_task(anext(iterator))
    while "u1" not in service._subscribers:
        await real_sleep(0)
    service._publish(InferenceEvent(InferenceEventKind.TOKEN, "u1", text="hello"))

    token = await asyncio.wait_for(first_chunk, 1)
    terminal_chunk = asyncio.create_task(anext(iterator))
    service._publish(InferenceEvent(InferenceEventKind.DONE, "u1", reply_id="r1"), terminal=True)
    terminal = await asyncio.wait_for(terminal_chunk, 1)

    assert token == ('event: token\ndata: {"message_id":"u1","text":"hello"}\n\n')
    assert terminal == 'event: done\ndata: {"message_id":"u1","reply_id":"r1"}\n\n'
    with pytest.raises(StopAsyncIteration):
        await anext(iterator)
    assert "u1" not in service._subscribers
    await service.shutdown()
    store.close()


async def test_sse_wait_cancellation_unsubscribes_without_cancelling_worker(monkeypatch):
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"}, status="running")
    service = make_stub_service()
    unsubscribe_count = 0
    original_unsubscribe = service.unsubscribe

    def unsubscribe(message_id, subscription):
        nonlocal unsubscribe_count
        unsubscribe_count += 1
        original_unsubscribe(message_id, subscription)

    monkeypatch.setattr(service, "unsubscribe", unsubscribe)
    monkeypatch.setattr(
        service,
        "cancel",
        lambda message_id: (_ for _ in ()).throw(AssertionError("disconnect cancelled worker")),
    )
    response = await stream_message("s1", "u1", store, service)
    wait = asyncio.create_task(anext(response.body_iterator))
    while "u1" not in service._subscribers:
        await asyncio.sleep(0)

    wait.cancel()
    with pytest.raises(asyncio.CancelledError):
        await wait

    assert unsubscribe_count == 1
    assert "u1" not in service._subscribers
    service._publish(InferenceEvent(InferenceEventKind.DONE, "u1", reply_id="r1"), terminal=True)
    assert service._terminal_events["u1"].reply_id == "r1"
    await service.shutdown()
    store.close()
