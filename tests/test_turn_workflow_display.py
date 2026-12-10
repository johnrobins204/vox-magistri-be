from __future__ import annotations

from app.schemas.adjudication import AdjudicationOutcome, NarratorOutcome
from app.services.adjudication_pipeline import PipelineResult
from app.services.turn_workflow_display import (
    display_narration,
    record_display_failure,
    save_display_state,
)


class DisplayStore:
    def __init__(self) -> None:
        self.calls: list[tuple[str, tuple[object, ...], dict[str, object]]] = []

    def get_encounter(self, session_id: str) -> dict[str, object] | None:
        self.calls.append(("get_encounter", (session_id,), {}))
        return {"id": "encounter-1"}

    def get_character(self, session_id: str) -> dict[str, object] | None:
        self.calls.append(("get_character", (session_id,), {}))
        return {"id": "hero-1"}

    def save_committed_turn_display(self, *args, **kwargs):
        self.calls.append(("save_committed_turn_display", args, kwargs))
        return {"status": kwargs["status"]}


class DisplayTools:
    def __init__(self, tools: dict[str, str] | None = None) -> None:
        self.tools = tools if tools is not None else {"narrate": "narrate"}
        self.calls: list[tuple[str, str, dict[str, object]]] = []

    def list_tools(self) -> dict[str, str]:
        return self.tools

    def invoke(
        self,
        name: str,
        args: str = "",
        context: dict[str, object] | None = None,
        *,
        client_context: dict[str, object] | None = None,
    ) -> dict[str, object]:
        del client_context
        self.calls.append((name, args, context or {}))
        return {"text": "tool narration", "meta": {"tool": name}}


class DisplayPipeline:
    def __init__(self) -> None:
        self.states = []

    def run(self, state, voice=None):
        self.states.append(state)
        return PipelineResult(
            adjudication=AdjudicationOutcome(
                outcome="success",
                reason="Verified",
                targets=[],
                consequences=[],
                notes=None,
            ),
            narrator=NarratorOutcome(narration="pipeline narration"),
            fallbacks=["narrator"],
        )


def test_display_narration_uses_only_public_store_and_pipeline_contracts():
    store = DisplayStore()
    tools = DisplayTools()
    pipeline = DisplayPipeline()

    result = display_narration(
        "session-1",
        "I inspect the gate",
        {"identity": "turn-1"},
        [{"step_id": "step-1"}],
        tool_service=tools,
        store=store,
        pipeline=pipeline,
    )

    assert result["text"] == "pipeline narration"
    assert result["meta"]["fallbacks"] == ["narrator"]
    assert [call[0] for call in store.calls] == ["get_encounter", "get_character"]
    assert pipeline.states[0].prompt == "I inspect the gate"
    assert pipeline.states[0].committed_turn == {"identity": "turn-1"}
    assert tools.calls == []


def test_display_narration_preserves_tool_fallback_paths():
    for tools, pipeline in (
        (DisplayTools(), None),
        (DisplayTools(tools={}), DisplayPipeline()),
    ):
        result = display_narration(
            "session-1",
            "Narrate this",
            {},
            [],
            tool_service=tools,
            store=DisplayStore(),
            pipeline=pipeline,
        )

        assert result == {"text": "tool narration", "meta": {"tool": "narrate"}}
        assert tools.calls == [("narrate", "Narrate this", {"session_id": "session-1"})]


def test_display_state_persistence_preserves_all_fields():
    store = DisplayStore()

    save_display_state(
        store,
        "session-1",
        "turn-1",
        status="display_failed",
        narration="partial",
        display_error="model unavailable",
        retryable=True,
        declaration_message_id="declaration-1",
        reply_message_id="reply-1",
    )

    assert store.calls == [
        (
            "save_committed_turn_display",
            ("session-1", "turn-1"),
            {
                "status": "display_failed",
                "narration": "partial",
                "display_error": "model unavailable",
                "retryable": True,
                "declaration_message_id": "declaration-1",
                "reply_message_id": "reply-1",
            },
        )
    ]


def test_display_failure_persistence_remains_fail_soft_and_retryable():
    class FailingStore(DisplayStore):
        def save_committed_turn_display(self, *args, **kwargs):
            del args, kwargs
            raise RuntimeError("database unavailable")

    result = record_display_failure(
        FailingStore(),
        "session-1",
        "turn-1",
        "model unavailable",
        declaration_message_id="declaration-1",
    )

    assert result == ("model unavailable; display failure persistence failed: database unavailable")
