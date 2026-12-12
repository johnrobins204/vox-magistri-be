from app.services.messages import submit_user_message
from tests.session_helpers import FakeInference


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
