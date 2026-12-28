import copy

import pytest

from app.intelligence.tools import ToolError
from app.intelligence.tools.narrate import run
from app.models.character import Character
from app.models.encounter import EncounterState
from app.services.tool_sdk_adapters import build_tool_services
from tests.fixtures.workflow_helpers import WorkflowInference


class LastTurnStore:
    def __init__(self, turns=None, messages=None):
        self.turns = turns or []
        self.messages = messages or []
        self.saved = []
        self.created = []
        self.character = Character.model_validate(
            {
                "id": "hero",
                "identity": {"name": "Hero"},
                "hit_points": {"current": 8, "maximum": 10, "temporary": 0},
            }
        ).model_dump(mode="json")
        self.encounter = EncounterState.model_validate(
            {"id": "enc-1", "active": False, "round": 2, "participants": []}
        ).model_dump(mode="json")
        self.economy = {"action": 1, "bonus": 1}
        self.audit = [{"event": "committed", "identity": "turn-1"}]
        self.draft = {"draft_id": "d-1", "revision": 1, "lifecycle": "committed"}

    def list_committed_turns(self, session_id):
        return list(self.turns)

    def list_messages(self, session_id):
        return list(self.messages)

    def get_character(self, session_id):
        return self.character

    def get_encounter(self, session_id):
        return self.encounter

    def save_committed_turn_display(self, *args, **kwargs):
        self.saved.append((args, kwargs))
        return kwargs

    def create_message(self, session_id, message_id, payload, status="queued"):
        row = {"id": message_id, "session_id": session_id, "status": status, **payload}
        self.created.append(row)
        return row


class Inference(WorkflowInference):
    def __init__(self, reply='```json\n{"narration":"The hero advances."}\n```', error=None):
        self.reply = reply
        self.error = error
        self.calls = []

    def chat(self, messages, emit_token, *, role=None):
        self.calls.append(messages[0]["content"])
        if self.error:
            raise self.error
        emit_token(self.reply)
        return self.reply


def _turn(identity, prompt="I move", at="2026-01-02T00:00:00Z"):
    return {
        "id": identity,
        "session_id": "s-1",
        "identity": identity,
        "draft_id": "d-1",
        "revision": 1,
        "committed_at": at,
        "turn": {
            "prompt": prompt,
            "plan": {"steps": [{"kind": "move", "distance_feet": 5}]},
            "outcomes": [{"step_id": "move", "status": "completed", "result": {"text": "Moved"}}],
            "economy": {"secret": "unchanged"},
        },
    }


def test_last_turn_selects_latest_and_excludes_admin_draft_and_commands():
    old = _turn("turn-old", "old", "2026-01-01T00:00:00Z")
    latest = _turn("turn-new", "new", "2026-01-03T00:00:00Z")
    store = LastTurnStore(
        turns=[old, latest],
        messages=[
            {
                "id": "u1",
                "role": "user",
                "status": "completed",
                "canon": True,
                "meta": {"kind": "narrative"},
                "content": "I enter the hall",
            },
            {
                "id": "a1",
                "role": "assistant",
                "status": "completed",
                "canon": True,
                "meta": {"kind": "narrative"},
                "content": "Lanterns flare.",
            },
            {
                "id": "bad",
                "role": "assistant",
                "status": "completed",
                "canon": True,
                "meta": {"kind": "admin"},
                "content": "SECRET ADMIN TEXT",
            },
            {
                "id": "draft",
                "role": "assistant",
                "status": "completed",
                "canon": True,
                "meta": {"draft": True},
                "content": "DRAFT TEXT",
            },
            {
                "id": "cmd",
                "role": "user",
                "status": "completed",
                "canon": True,
                "meta": {"kind": "narrative"},
                "content": "/narrate last-turn",
            },
        ],
    )
    inference = Inference()

    result = run(
        " LAST-TURN ",
        {"store": store, "session_id": "s-1", "inference": inference, "services": build_tool_services({"store": store, "session_id": "s-1", "inference": inference})},
    )

    assert result["meta"]["turn_identity"] == "turn-new"
    assert len(inference.calls) >= 1
    prompt = "\n".join(inference.calls)
    assert "new" in prompt
    assert "SECRET ADMIN TEXT" not in prompt
    assert "DRAFT TEXT" not in prompt
    assert "/narrate last-turn" not in prompt


def test_last_turn_success_preserves_authoritative_state_without_mutation():
    turn = _turn("turn-1")
    store = LastTurnStore(turns=[turn])
    inference = Inference(reply='```json\n{"narration":"The hero moves."}\n```')
    before = {
        "turn": copy.deepcopy(store.turns),
        "character": copy.deepcopy(store.character),
        "encounter": copy.deepcopy(store.encounter),
        "economy": copy.deepcopy(store.economy),
        "audit": copy.deepcopy(store.audit),
        "draft": copy.deepcopy(store.draft),
    }

    result = run(
        "last-turn",
        {"store": store, "session_id": "s-1", "inference": inference, "services": build_tool_services({"store": store, "session_id": "s-1", "inference": inference})},
    )

    assert result["text"] == "The hero moves."
    assert result["meta"]["kind"] == "narrative"
    assert result["meta"]["turn_identity"] == "turn-1"
    assert len(inference.calls) >= 1
    assert store.saved == []
    assert store.created == []
    assert before["turn"] == store.turns
    assert before["character"] == store.character
    assert before["encounter"] == store.encounter
    assert before["economy"] == store.economy
    assert before["audit"] == store.audit
    assert before["draft"] == store.draft


def test_last_turn_failure_records_retryable_admin_error_without_recommit():
    turn = _turn("turn-1")
    store = LastTurnStore(turns=[turn])
    inference = Inference(error=RuntimeError("model unavailable"))

    with pytest.raises(ToolError, match="explicit narration failed"):
        run(
            "last-turn",
            {"store": store, "session_id": "s-1", "inference": inference, "services": build_tool_services({"store": store, "session_id": "s-1", "inference": inference})},
        )

    assert len(inference.calls) == 3
    assert len(store.saved) == 1
    args, kwargs = store.saved[0]
    assert kwargs["status"] == "display_failed"
    assert kwargs["retryable"] is True
    assert args[1] == "turn-1"
    assert len(store.created) == 1
    assert store.created[0]["meta"]["kind"] == "admin"
    assert store.created[0]["meta"]["retryable"] is True
    assert store.created[0]["meta"]["turn_identity"] == "turn-1"


def test_last_turn_adjudicator_fallback_still_narrates():
    turn = _turn("turn-1")
    store = LastTurnStore(turns=[turn])

    class MixedInference(WorkflowInference):
        def __init__(self):
            self.calls = []

        def chat(self, messages, emit_token, *, role=None):
            self.calls.append(messages[0]["content"])
            if len(self.calls) == 1:
                return "not json"
            reply = '```json\n{"narration":"The committed turn resolves."}\n```'
            emit_token(reply)
            return reply

    inference = MixedInference()
    result = run(
        "last-turn",
        {"store": store, "session_id": "s-1", "inference": inference, "services": build_tool_services({"store": store, "session_id": "s-1", "inference": inference})},
    )

    assert result["text"] == "The committed turn resolves."
    assert store.saved == []
    assert store.created == []


def test_last_turn_narrator_fallback_is_retryable():
    turn = _turn("turn-1")
    store = LastTurnStore(turns=[turn])

    class NarratorFailure(WorkflowInference):
        def __init__(self):
            self.calls = []

        def chat(self, messages, emit_token, *, role=None):
            self.calls.append(messages[0]["content"])
            if len(self.calls) == 1:
                return '{"outcome":"partial","reason":"The move remains uncertain.","targets":[],"consequences":[],"notes":null}'
            return "not fenced"

    inference = NarratorFailure()
    with pytest.raises(ToolError, match="explicit narration failed"):
        run(
            "last-turn",
            {"store": store, "session_id": "s-1", "inference": inference, "services": build_tool_services({"store": store, "session_id": "s-1", "inference": inference})},
        )

    assert len(inference.calls) == 3
    assert len(store.saved) == 1
    args, kwargs = store.saved[0]
    assert args[1] == "turn-1"
    assert kwargs["status"] == "display_failed"
    assert kwargs["retryable"] is True


def test_last_turn_no_committed_turn_has_no_model_or_message():
    store = LastTurnStore()
    inference = Inference()

    with pytest.raises(ToolError, match="No committed turn is available"):
        run(
            "last-turn",
            {"store": store, "session_id": "s-1", "inference": inference, "services": build_tool_services({"store": store, "session_id": "s-1", "inference": inference})},
        )

    assert inference.calls == []
    assert store.created == []
