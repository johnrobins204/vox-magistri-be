import asyncio

from fastapi.testclient import TestClient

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
