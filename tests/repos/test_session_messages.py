import asyncio
import threading

from fastapi import Response

from app.api.v1.session import post_message
from app.schemas.v1 import MessageCreateReq
from app.services.messages import submit_user_message
from tests.fixtures.session_helpers import AUTH, FakeInference


def test_rest_shared_submission_ignores_client_kind(session_store):
    session_store.create_session("s1")
    message, created, _queued = submit_user_message(
        store=session_store,
        inference=FakeInference(),
        session_id="s1",
        payload={"content": "hello", "meta": {"kind": "unknown"}},
    )
    assert created
    assert message["meta"]["kind"] == "admin"


def test_rest_message_request_preserves_submission_shape(stub_client, session_store):
    session_store.create_session("s1")

    response = stub_client.post(
        "/api/v1/sessions/s1/messages",
        json={"content": "hello", "meta": {"tone": "bright"}},
        headers=AUTH,
    )

    assert response.status_code == 202
    assert response.json() == {
        "message_id": response.json()["message_id"],
        "status": "queued",
        "queue_position": 0,
    }
    stored = session_store.get_session("s1")[0]
    assert stored["content"] == "hello"
    assert stored["role"] == "user"
    assert stored["meta"]["tone"] == "bright"
    assert stored["meta"]["kind"] == "admin"


def test_rest_and_websocket_duplicate_submission_race_enqueues_once(
    stub_client, stub_svc, session_store, monkeypatch
):
    session_store.create_session("s1")
    entered = threading.Event()
    release = threading.Event()
    original_enqueue = stub_svc.enqueue
    calls = []
    result = {}

    def blocked_enqueue(**kwargs):
        calls.append(kwargs["message_id"])
        entered.set()
        assert release.wait(timeout=2)
        return original_enqueue(**kwargs)

    monkeypatch.setattr(stub_svc, "enqueue", blocked_enqueue)

    def submit_rest():
        result["response"] = asyncio.run(
            post_message(
                "s1",
                MessageCreateReq(content="same", client_message_id="cross-transport"),
                Response(),
                session_store,
                stub_svc,
            )
        )

    thread = threading.Thread(target=submit_rest)
    thread.start()
    assert entered.wait(timeout=1)

    with stub_client.websocket_connect("/api/v1/ws/sessions/s1?token=dev") as websocket:
        websocket.receive_json()
        websocket.send_json(
            {
                "action": "user_message",
                "text": "same",
                "client_message_id": "cross-transport",
            }
        )
        release.set()
        entry = websocket.receive_json()

    thread.join(timeout=1)
    assert not thread.is_alive()
    assert result["response"]["status"] == "queued"
    assert entry["type"] == "entry"
    assert len(session_store.list_messages("s1")) <= 2  # one source plus at most its reply
    [source] = [m for m in session_store.list_messages("s1") if m["role"] == "user"]
    assert source["client_message_id"] == "cross-transport"
    assert calls == [source["id"]]
