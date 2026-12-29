import asyncio

from app.intelligence.adjudication import assemble_adjudication_state
from app.intelligence.voice_configs.voice_types import VoiceParams
from app.intelligence.workflows import WorkflowSubmission, resolve_workflow
from app.services.adjudication_pipeline import AdjudicationPipeline
from app.type_defs import InferenceEventKind
from tests.fixtures.session_helpers import make_stub_service

VOICE = VoiceParams(
    "tense",
    "classic_dm",
    "short",
    "balanced",
    "moderate",
)


def _state():
    return assemble_adjudication_state(
        "Defend the bridge",
        action_evidence=[{"type": "roll", "value": 18, "dc": 15}],
        encounter={"id": "enc-1"},
        character={"id": "hero-1"},
    )


def test_complex_adjudication_uses_registered_sequential_typed_steps(monkeypatch):
    service = make_stub_service()
    replies = [
        (
            '{"outcome":"success","reason":"The guard yields.",'
            '"targets":["guard-1"],"consequences":[],"notes":"verified"}'
        ),
        '```json\n{"narration":"The guard steps aside."}\n```',
    ]
    calls = []
    subscriber = service.subscribe("adjudication-message", include_traces=True)

    def chat(messages, **kwargs):
        calls.append(messages)
        return replies.pop(0)

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        pipeline = AdjudicationPipeline(service)
        pipeline.message_id = "adjudication-message"
        result = pipeline.run(_state(), VOICE)
    finally:
        asyncio.run(service.shutdown())

    workflow = resolve_workflow(WorkflowSubmission(workflow="adjudication_narration", input={}))
    assert [step.declaration.name for step in workflow.steps] == [
        "adjudication.adjudicate",
        "adjudication.narrate",
    ]
    assert len(calls) == 2
    assert "ADJUDICATION_STATE" in calls[0][0]["content"]
    assert '"outcome":"success"' in calls[1][0]["content"]
    assert result.adjudication.outcome == "success"
    assert result.narrator.narration == "The guard steps aside."
    assert [event.trace["step"] for event in subscriber.drain() if event.trace is not None] == [
        "adjudication.adjudicate",
        "adjudication.adjudicate",
        "adjudication.narrate",
        "adjudication.narrate",
    ]


def test_complex_workflow_tokens_only_publish_validated_final_narration(monkeypatch):
    service = make_stub_service()
    narrator_attempts = 0
    subscriber = service.subscribe("confidential-adjudication")

    def chat(messages, **kwargs):
        nonlocal narrator_attempts
        prompt = messages[0]["content"]
        if "ADJUDICATION_STATE" in prompt:
            return (
                '{"outcome":"success","reason":"The guard yields.",'
                '"targets":[],"consequences":[],"notes":"raw adjudicator JSON"}'
            )
        narrator_attempts += 1
        if narrator_attempts == 1:
            return "raw failed narrator attempt"
        return '```json\n{"narration":"The guard steps aside."}\n```'

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        pipeline = AdjudicationPipeline(service)
        pipeline.message_id = "confidential-adjudication"
        result = pipeline.run(_state(), VOICE)
        events = subscriber.drain()
    finally:
        asyncio.run(service.shutdown())

    token_events = [event for event in events if event.kind == InferenceEventKind.TOKEN]
    assert narrator_attempts == 2
    assert result.narrator.narration == "The guard steps aside."
    assert [event.text for event in token_events] == ["The guard steps aside."]


def test_retry_exhaustion_uses_typed_fallback_without_losing_shared_state(monkeypatch):
    service = make_stub_service()
    attempts = []

    def chat(messages, **kwargs):
        attempts.append(messages[0]["content"])
        if "ADJUDICATION_STATE" in messages[0]["content"]:
            raise RuntimeError("adjudicator unavailable")
        return '```json\n{"narration":"The fallback resolves the turn."}\n```'

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        result = AdjudicationPipeline(service).run(_state(), VOICE)
    finally:
        asyncio.run(service.shutdown())

    declaration = resolve_workflow(
        WorkflowSubmission(workflow="adjudication_narration", input={})
    ).steps
    assert declaration[0].declaration.retries == 0
    assert sum("ADJUDICATION_STATE" in prompt for prompt in attempts) == 1
    assert sum("VALIDATED_ADJUDICATION" in prompt for prompt in attempts) == 1
    assert result.fallbacks == ["adjudicator"]
    assert result.adjudication.outcome == "success"
    assert result.narrator.narration == "The fallback resolves the turn."


def test_narrator_retry_exhaustion_preserves_existing_fallback(monkeypatch):
    service = make_stub_service()
    attempts = []

    def chat(messages, **kwargs):
        attempts.append(messages[0]["content"])
        if "ADJUDICATION_STATE" in messages[0]["content"]:
            return (
                '{"outcome":"fail","reason":"The guard holds.",'
                '"targets":[],"consequences":[],"notes":null}'
            )
        return "not fenced"

    monkeypatch.setattr(service._client, "chat", chat)
    try:
        result = AdjudicationPipeline(service).run(_state(), VOICE)
    finally:
        asyncio.run(service.shutdown())

    declaration = resolve_workflow(
        WorkflowSubmission(workflow="adjudication_narration", input={})
    ).steps
    assert declaration[1].declaration.retries == 1
    assert sum("VALIDATED_ADJUDICATION" in prompt for prompt in attempts) == 2
    assert result.fallbacks == ["narrator"]
    assert result.narrator.narration == "Failure: The guard holds."
