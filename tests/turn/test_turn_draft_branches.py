from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.services.turn.turn_draft_service import TurnDraftService, TurnDraftServiceError


def _step(**data):
    return SimpleNamespace(
        kind=data.get("kind"), action_id=data.get("action_id"), model_dump=lambda mode: data
    )


def _preview(monkeypatch, step, tool_service):
    monkeypatch.setattr(TurnDraftService, "_action_plan", staticmethod(lambda draft: object()))
    draft = SimpleNamespace(plan=SimpleNamespace(steps=[step], actor_id="actor"))
    TurnDraftService(MagicMock(), tool_service=tool_service)._preview_whole_plan("s", draft)


def test_preview_requires_tool_service(monkeypatch):
    with pytest.raises(TurnDraftServiceError, match="Tool preflight unavailable"):
        _preview(monkeypatch, _step(kind="move"), None)


def test_preview_skips_steps_without_a_tool(monkeypatch):
    tools = MagicMock()
    _preview(monkeypatch, _step(kind="move"), tools)
    tools.preflight.assert_not_called()


def test_preview_attack_requires_target(monkeypatch):
    with pytest.raises(TurnDraftServiceError, match="Step 1: target not found"):
        _preview(monkeypatch, _step(kind="action", action_id="attack"), MagicMock())


def test_preview_wraps_preflight_errors(monkeypatch):
    tools = MagicMock()
    tools.preflight.side_effect = RuntimeError("boom")
    with pytest.raises(TurnDraftServiceError, match="Step 1: boom"):
        _preview(monkeypatch, _step(tool="roll"), tools)


def test_start_rejects_malformed_explicit_plan():
    from pydantic import ValidationError

    store = MagicMock()
    store.get_turn_draft.return_value = None

    service = TurnDraftService(store)

    with pytest.raises(ValidationError):
        service.start_turn(
            "session-1",
            "go",
            plan={"steps": [{"kind": "unknown"}]},
        )

    store.start_turn_draft.assert_not_called()
