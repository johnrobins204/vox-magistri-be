import threading
import uuid

import pytest

from app.repos import SqliteSessionStore
from app.services.messages import build_snapshot, submit_user_message
from tests.fixtures.session_helpers import FakeInference, make_stub_service, wait_idle


def _store_with_session(session_id: str = "s1") -> SqliteSessionStore:
    store = SqliteSessionStore(":memory:")
    store.create_session(session_id)
    return store


def _payload(content: str = "hi", client_message_id=None) -> dict:
    return {
        "client_message_id": client_message_id,
        "role": "user",
        "content": content,
        "meta": None,
    }


def test_submit_creates_user_message_and_enqueues():
    store = _store_with_session("s1")
    inference = FakeInference()

    msg, created, queued = submit_user_message(
        store=store, inference=inference, session_id="s1", payload=_payload("hi")
    )

    assert created is True
    assert queued is True
    assert msg["role"] == "user"
    assert msg["content"] == "hi"
    uuid.UUID(msg["id"])
    stored = store.list_messages("s1")
    assert len(stored) == 1
    assert stored[0]["id"] == msg["id"]
    assert len(inference.calls) == 1
    call = inference.calls[0]
    assert call["session_id"] == "s1"
    assert call["message_id"] == msg["id"]
    assert call["prompt"] == "hi"
    assert call["store"] is store


def test_submit_forces_user_role_and_strips_reserved_meta(session_store):
    from app.services.messages import submit_user_message
    from tests.fixtures.session_helpers import FakeInference

    session_store.create_session("s1")
    message, created, _queued = submit_user_message(
        store=session_store,
        inference=FakeInference(),
        session_id="s1",
        payload={
            "role": "assistant",
            "content": "hi",
            "meta": {"reply_to": "x", "keep": 1},
        },
    )
    assert created
    assert message["role"] == "user"
    assert message["meta"] == {"keep": 1, "kind": "admin"}


def test_submit_idempotent_on_client_message_id():
    store = _store_with_session("s1")
    inference = FakeInference()
    payload = _payload("hi", client_message_id="c1")

    m1, created1, queued1 = submit_user_message(
        store=store, inference=inference, session_id="s1", payload=payload
    )
    m2, created2, queued2 = submit_user_message(
        store=store, inference=inference, session_id="s1", payload=payload
    )

    assert (created1, queued1) == (True, True)
    assert (created2, queued2) == (False, False)
    assert m2["id"] == m1["id"]
    assert len(store.list_messages("s1")) == 1
    assert len(inference.calls) == 1


def test_concurrent_duplicate_submission_creates_and_enqueues_once():
    store = _store_with_session("s1")
    inference = FakeInference()
    barrier = threading.Barrier(3)
    results = []

    def submit():
        barrier.wait()
        results.append(
            submit_user_message(
                store=store,
                inference=inference,
                session_id="s1",
                payload=_payload("hi", client_message_id="same"),
            )
        )

    threads = [threading.Thread(target=submit) for _ in range(2)]
    for thread in threads:
        thread.start()
    barrier.wait()
    for thread in threads:
        thread.join(timeout=1)

    assert sum(result[1] for result in results) == 1
    assert len(store.list_messages("s1")) == 1
    assert len(inference.calls) == 1


def test_submit_reports_queue_full():
    store = _store_with_session("s1")
    inference = FakeInference(accept=False)

    msg, created, queued = submit_user_message(
        store=store, inference=inference, session_id="s1", payload=_payload("hi")
    )

    assert created is True
    assert queued is False
    stored_ids = [m["id"] for m in store.list_messages("s1")]
    assert stored_ids == [msg["id"]]


def test_unexpected_enqueue_failure_marks_created_row_error():
    store = _store_with_session("s1")

    class BrokenInference(FakeInference):
        def enqueue(self, **kwargs):
            raise RuntimeError("queue unavailable")

    with pytest.raises(RuntimeError, match="queue unavailable"):
        submit_user_message(
            store=store,
            inference=BrokenInference(),
            session_id="s1",
            payload=_payload("hi", client_message_id="broken"),
        )

    [stored] = store.list_messages("s1")
    assert stored["status"] == "error"
    assert stored["meta"]["error"] == "queue unavailable"


def test_enqueue_store_failure_cannot_leave_an_executable_queued_row(monkeypatch):
    store = _store_with_session("s1")
    service = make_stub_service()
    original = store.update_message_status
    failed = False

    def fail_first_queued(session_id, message_id, status, meta=None):
        nonlocal failed
        if status == "queued" and not failed:
            failed = True
            raise RuntimeError("store queue marker failed")
        return original(session_id, message_id, status, meta)

    monkeypatch.setattr(store, "update_message_status", fail_first_queued)
    try:
        with pytest.raises(RuntimeError, match="store queue marker failed"):
            submit_user_message(
                store=store,
                inference=service,
                session_id="s1",
                payload=_payload("hi"),
            )
    finally:
        import asyncio

        asyncio.run(service.shutdown())

    [stored] = store.list_messages("s1")
    assert stored["status"] == "error"
    assert stored["meta"]["error"] == "store queue marker failed"
    assert service._queue.empty()


def test_queue_insertion_exception_removes_untracked_executable_work(monkeypatch):
    store = _store_with_session("s1")
    service = make_stub_service()
    calls = []
    monkeypatch.setattr(
        service._client,
        "chat_stream",
        lambda *args, **kwargs: calls.append("called") or iter(["reply"]),
    )
    put = service._queue.put_nowait

    def insert_then_raise(job):
        put(job)
        raise RuntimeError("queue insertion bookkeeping failed")

    monkeypatch.setattr(service._queue, "put_nowait", insert_then_raise)
    try:
        with pytest.raises(RuntimeError, match="queue insertion bookkeeping failed"):
            submit_user_message(
                store=store,
                inference=service,
                session_id="s1",
                payload=_payload("hi", client_message_id="queue-race"),
            )
        wait_idle(service)
    finally:
        import asyncio

        asyncio.run(service.shutdown())

    [stored] = store.list_messages("s1")
    assert stored["status"] == "error"
    assert service.queue_position(stored["id"]) is None
    assert stored["id"] not in service._tracked_messages
    assert calls == []
    assert stored["meta"]["error"] == "queue insertion bookkeeping failed"
    assert service._queue.empty()


def test_build_snapshot_returns_copies():
    store = _store_with_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello", "meta": {"k": "v"}})

    snap = build_snapshot(store, "s1")

    assert snap["session_id"] == "s1"
    assert len(snap["entries"]) == 1
    assert isinstance(snap["snapshot_at"], float)

    snap["entries"][0]["content"] = "changed"
    snap["entries"][0]["meta"]["k"] = "changed"
    snap["entries"].append({})

    stored = store.list_messages("s1")
    assert len(stored) == 1
    assert stored[0]["content"] == "hello"
    assert stored[0]["meta"]["k"] == "v"


def test_build_snapshot_unknown_session_is_none():
    store = _store_with_session("s1")

    assert build_snapshot(store, "nope") is None
    assert build_snapshot(store, "1") is None
    assert store.get_session("nope") is None


def test_create_payload_cannot_set_canon_or_revisions():
    store = _store_with_session("s1")

    msg, created, _queued = submit_user_message(
        store=store,
        inference=FakeInference(),
        session_id="s1",
        payload={**_payload("hi"), "canon": False, "meta": {"revisions": ["x"]}},
    )

    assert created is True
    assert msg["canon"] is True
    assert "revisions" not in msg["meta"]
    stored = store.list_messages("s1")[0]
    assert stored["canon"] is True
    assert "revisions" not in stored["meta"]
