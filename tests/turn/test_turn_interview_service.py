"""Behavioral tests for the contextual turn interview service."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from app.intelligence.workflows import WorkflowSubmission
from app.repos import SqliteSessionStore
from app.services.turn.turn_interview_service import (
    TurnInterviewError,
    TurnInterviewService,
)
from app.type_defs import InferenceRole


class FakeInference:
    def __init__(self, reply: str = "You can move up to your remaining speed."):
        self.reply = reply
        self.calls = []
        self.failure = None

    def submit_workflow(
        self,
        submission,
        *,
        message_id=None,
        role=InferenceRole.NARRATION,
        request_options=None,
    ):
        self.calls.append({
            "submission": submission,
            "message_id": message_id,
            "role": role,
        })

        if self.failure is not None:
            raise self.failure

        return SimpleNamespace(text=self.reply)


@pytest.fixture
def interview_env(monkeypatch):
    store = SqliteSessionStore(":memory:")
    store.create_session("session-1")

    draft = store.start_turn_draft(
        "session-1",
        {
            "draft_id": "draft-1",
            "session_id": "session-1",
            "revision": 1,
            "lifecycle": "active",
            "prompt": "I want to move toward the goblin.",
            "plan": {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [],
            },
            "validation": {
                "valid": True,
                "errors": [],
                "guidance": [],
            },
        },
    )

    inference = FakeInference()
    service = TurnInterviewService(store, inference)

    yield store, service, inference, draft

    store.close()


def test_successful_interview_persists_question_and_reply(interview_env):
    store, service, inference, _ = interview_env

    result = service.interview(
        "session-1",
        "draft-1",
        1,
        "request-1",
        "How far can I move?",
    )

    assert result["reply"] == inference.reply
    assert result["authoritative"] is False
    assert len(inference.calls) == 1

    call = inference.calls[0]
    assert isinstance(call["submission"], WorkflowSubmission)
    assert call["submission"].workflow == "plain_chat"
    assert call["role"] == InferenceRole.NARRATION

    question = store.get_message("session-1", result["message_id"])
    reply = store.get_message("session-1", result["reply_id"])

    assert question["status"] == "completed"
    assert question["content"] == "How far can I move?"
    assert reply["content"] == inference.reply
    assert reply["meta"]["reply_to"] == result["message_id"]
    assert reply["meta"]["authoritative"] is False


def test_completed_request_replays_without_model_call(interview_env):
    _, service, inference, _ = interview_env

    first = service.interview(
        "session-1", "draft-1", 1, "request-1", "Can I move?"
    )
    second = service.interview(
        "session-1", "draft-1", 1, "request-1", "Can I move?"
    )

    assert second == first
    assert len(inference.calls) == 1


def test_same_request_id_with_different_question_is_rejected(interview_env):
    _, service, inference, _ = interview_env

    service.interview(
        "session-1", "draft-1", 1, "request-1", "Can I move?"
    )

    with pytest.raises(TurnInterviewError, match="different question"):
        service.interview(
            "session-1", "draft-1", 1, "request-1", "Can I attack?"
        )

    assert len(inference.calls) == 1


def test_stale_revision_is_rejected(interview_env):
    _, service, inference, _ = interview_env

    with pytest.raises(TurnInterviewError, match="stale_revision"):
        service.interview(
            "session-1", "draft-1", 99, "request-1", "Can I move?"
        )

    assert inference.calls == []


def test_missing_draft_is_rejected(interview_env):
    _, service, inference, _ = interview_env

    with pytest.raises(TurnInterviewError, match="draft_not_found"):
        service.interview(
            "session-1", "missing-draft", 1, "request-1", "Can I move?"
        )

    assert inference.calls == []


def test_inference_failure_marks_question_as_error(interview_env):
    store, service, inference, _ = interview_env
    inference.failure = RuntimeError("model unavailable")

    with pytest.raises(RuntimeError, match="model unavailable"):
        service.interview(
            "session-1", "draft-1", 1, "request-failed", "Can I move?"
        )

    message_id = service._message_id(
        "session-1", "draft-1", "request-failed"
    )
    question = store.get_message("session-1", message_id)

    assert question["status"] == "error"
    assert question["meta"]["interview_error"] is True

    replies = [
        row for row in store.list_messages("session-1")
        if row["role"] == "assistant"
        and row["meta"].get("turn_interview") == "reply"
    ]
    assert replies == []


def test_multiple_exchanges_preserve_conversation_history(interview_env):
    _, service, inference, _ = interview_env

    service.interview(
        "session-1", "draft-1", 1, "request-1", "Can I move?"
    )

    service.interview(
        "session-1", "draft-1", 1, "request-2", "Can I attack afterward?"
    )

    assert len(inference.calls) == 2

    messages = inference.calls[1]["submission"].input["messages"]

    assert any(
        message["role"] == "user"
        and message["content"] == "Can I move?"
        for message in messages
    )

    assert any(
        message["role"] == "assistant"
        and message["content"] == inference.reply
        for message in messages
    )

    assert messages[-1]["content"] == "Can I attack afterward?"


def test_interview_does_not_mutate_game_state(interview_env):
    store, service, _, _ = interview_env

    before_character = store.get_character("session-1")
    before_encounter = store.get_encounter("session-1")

    service.interview(
        "session-1", "draft-1", 1, "request-1", "Can I move?"
    )

    assert store.get_character("session-1") == before_character
    assert store.get_encounter("session-1") == before_encounter
    assert store.list_mutation_audit("session-1") == []


def test_history_returns_only_current_draft_exchanges(interview_env):
    _, service, _, _ = interview_env

    service.interview(
        "session-1", "draft-1", 1, "request-1", "Can I move?"
    )

    history = service.history("session-1", "draft-1", 1)

    assert len(history) == 2
    assert [item["role"] for item in history] == ["user", "assistant"]
    assert history[0]["content"] == "Can I move?"


def test_concurrent_duplicate_requests_generate_only_one_reply(interview_env):
    """A duplicate request must not invoke the model while the first is running."""
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    store, service, inference, _ = interview_env

    entered_model = Event()
    release_model = Event()

    original_submit = inference.submit_workflow

    def blocked_submit(*args, **kwargs):
        entered_model.set()
        if not release_model.wait(timeout=5):
            raise TimeoutError("model was not released")
        return original_submit(*args, **kwargs)

    inference.submit_workflow = blocked_submit

    def submit():
        return service.interview(
            "session-1",
            "draft-1",
            1,
            "concurrent-request",
            "Can I move toward the goblin?",
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        first = executor.submit(submit)

        assert entered_model.wait(timeout=5), "First request never reached inference"

        try:
            with pytest.raises(TurnInterviewError, match="interview_in_progress"):
                submit()
        finally:
            release_model.set()

        completed = first.result(timeout=5)

    assert completed["reply"] == inference.reply
    assert len(inference.calls) == 1

    message_id = service._message_id(
        "session-1",
        "draft-1",
        "concurrent-request",
    )

    questions = [
        row
        for row in store.list_messages("session-1")
        if row["id"] == message_id
    ]

    replies = [
        row
        for row in store.list_messages("session-1")
        if row["role"] == "assistant"
        and row["meta"].get("reply_to") == message_id
    ]

    assert len(questions) == 1
    assert len(replies) == 1

    replayed = submit()

    assert replayed == completed
    assert len(inference.calls) == 1


def test_reply_persistence_failure_marks_question_failed(interview_env, monkeypatch):
    """A failed reply write must not leave a completed-looking interview."""
    store, service, inference, _ = interview_env

    original_commit = store.commit_inference_reply

    def failing_commit(*args, **kwargs):
        raise RuntimeError("reply persistence unavailable")

    monkeypatch.setattr(store, "commit_inference_reply", failing_commit)

    with pytest.raises(RuntimeError, match="reply persistence unavailable"):
        service.interview(
            "session-1",
            "draft-1",
            1,
            "persistence-failure",
            "Can I attack after moving?",
        )

    message_id = service._message_id(
        "session-1",
        "draft-1",
        "persistence-failure",
    )

    question = store.get_message("session-1", message_id)

    assert question is not None
    assert question["status"] == "error"
    assert question["meta"]["interview_error"] is True

    replies = [
        row
        for row in store.list_messages("session-1")
        if row["role"] == "assistant"
        and row["meta"].get("reply_to") == message_id
    ]

    assert replies == []
    assert len(inference.calls) == 1

    with pytest.raises(
        TurnInterviewError,
        match="interview_failed_use_new_request_id",
    ):
        service.interview(
            "session-1",
            "draft-1",
            1,
            "persistence-failure",
            "Can I attack after moving?",
        )

    assert len(inference.calls) == 1

    # Explicit retry uses a fresh request identity.
    monkeypatch.setattr(store, "commit_inference_reply", original_commit)

    retried = service.interview(
        "session-1",
        "draft-1",
        1,
        "persistence-retry",
        "Can I attack after moving?",
    )

    assert retried["reply"] == inference.reply
    assert len(inference.calls) == 2
