from app.services.messages import submit_user_message
from tests.session_helpers import AUTH, FakeInference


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
