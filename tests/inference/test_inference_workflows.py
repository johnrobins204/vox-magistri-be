import asyncio
import threading
from dataclasses import replace

import pytest
from pydantic import ValidationError

from app.config import Settings
from app.intelligence.tools import monster, narrate
from app.intelligence.workflows.contracts import (
    PlainChatInput,
    PlainChatOutput,
    StepDeclaration,
    WorkflowSubmission,
)
from app.intelligence.workflows.executor import WorkflowExecutor
from app.intelligence.workflows.registry import RegisteredStep, resolve_workflow
from app.repos import SqliteSessionStore
from app.schemas.adjudication import AdjudicationState
from app.services import inference_service as inference_service_module
from app.services.adjudication_pipeline import (
    AdjudicationWorkflowInput,
    VoiceContract,
)
from app.services.tool_sdk_adapters import build_tool_services
from app.services.turn.turn_plan_guide import TurnPlanGuide
from app.type_defs import InferenceRole
from tests.fixtures.session_helpers import make_stub_service, wait_idle


class RecordingProvider:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []

    def chat(self, messages, emit_token, *, role):
        self.calls.append((role, messages))
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        emit_token(reply)
        return reply


def test_registry_is_closed_and_step_declarations_are_typed():
    declaration = StepDeclaration(name="plain_chat.generate", role=InferenceRole.NARRATION)
    workflow = resolve_workflow(WorkflowSubmission(workflow="plain_chat", input={}))

    assert workflow.steps[0].declaration == declaration
    assert workflow.steps[0].input_type is PlainChatInput
    assert workflow.steps[0].output_type is PlainChatOutput

    with pytest.raises(ValidationError):
        WorkflowSubmission(workflow="plain_chat", input={}, steps=["dynamic"])  # type: ignore[call-arg]
    with pytest.raises(ValidationError):
        WorkflowSubmission(workflow="client_supplied", input={})
    with pytest.raises(AttributeError):
        resolve_workflow(
            StepDeclaration(
                name="unknown",
                role=InferenceRole.NARRATION,
            )
        )  # type: ignore[arg-type]


def test_duplicate_steps_in_registered_workflow_are_rejected(monkeypatch):
    from app.intelligence.workflows import registry

    duplicate = StepDeclaration(name="plain_chat.generate", role=InferenceRole.NARRATION)
    monkeypatch.setitem(
        registry._WORKFLOW_DEFINITIONS,
        "duplicate",
        (duplicate, duplicate),
    )
    submission = WorkflowSubmission.model_construct(workflow="duplicate", input={})

    with pytest.raises(ValueError, match="duplicate workflow step"):
        resolve_workflow(submission)


@pytest.mark.parametrize(
    ("field", "value"), [("generations", 0), ("generations", 4), ("retries", -1), ("retries", 4)]
)
def test_generation_and_retry_bounds_fail_before_execution(field, value):
    with pytest.raises(ValidationError):
        StepDeclaration(
            name="plain_chat.generate",
            role=InferenceRole.NARRATION,
            **{field: value},
        )


def test_generation_and_retry_defaults_are_bounded():
    declaration = StepDeclaration(name="plain_chat.generate", role=InferenceRole.NARRATION)

    assert declaration.generations == 1
    assert declaration.retries == 0


def test_registered_steps_declare_closed_provider_roles():
    adjudication = resolve_workflow(WorkflowSubmission(workflow="adjudication_narration", input={}))
    rules = resolve_workflow(WorkflowSubmission(workflow="rules_query_expansion", input={}))
    training = resolve_workflow(WorkflowSubmission(workflow="rules_training_fallback", input={}))
    plain = resolve_workflow(WorkflowSubmission(workflow="plain_chat", input={}))

    assert [step.declaration.role for step in adjudication.steps] == [
        InferenceRole.ADJUDICATION,
        InferenceRole.NARRATION,
    ]
    assert rules.steps[0].declaration.role == InferenceRole.ADJUDICATION
    assert training.steps[0].declaration.role == InferenceRole.NARRATION
    assert plain.steps[0].declaration.role == InferenceRole.NARRATION

    with pytest.raises(ValidationError):
        StepDeclaration(name="plain_chat.generate")  # type: ignore[call-arg]
    with pytest.raises(ValidationError):
        StepDeclaration(name="plain_chat.generate", role="summarization")  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "declaration",
    [
        StepDeclaration.model_construct(name="plain_chat.generate"),
        StepDeclaration.model_construct(
            name="plain_chat.generate",
            role="summarization",
        ),
    ],
)
def test_missing_or_unknown_role_fails_before_provider_entry(declaration):
    provider = RecordingProvider(["unused"])
    workflow = replace(
        resolve_workflow(WorkflowSubmission(workflow="plain_chat", input={})),
        steps=(
            RegisteredStep(
                declaration=declaration,
                input_type=PlainChatInput,
                output_type=PlainChatOutput,
                run=resolve_workflow(WorkflowSubmission(workflow="plain_chat", input={}))
                .steps[0]
                .run,
            ),
        ),
    )

    with pytest.raises((AttributeError, ValueError)):
        WorkflowExecutor(provider).execute(
            workflow,
            WorkflowSubmission(
                workflow="plain_chat",
                input={"messages": [{"role": "user", "content": "question"}]},
            ),
            commit=lambda _output: None,
        )

    assert provider.calls == []


def test_registered_adjudication_and_narration_calls_resolve_distinct_profiles(monkeypatch):
    settings = Settings(
        ollama={
            "active_model": "active",
            "verifier_model": "verifier",
        },
        llm_models={
            "models": {
                "active": {},
                "verifier": {},
            }
        },
    )
    service = inference_service_module.OllamaInferenceService(settings)
    replies = [
        '{"outcome":"success","reason":"verified","targets":[],"consequences":[],"notes":null}',
        '{"narration":"The action resolves."}',
    ]
    calls = []

    def chat(messages, **kwargs):
        calls.append((kwargs["model"], messages))
        return replies.pop(0)

    monkeypatch.setattr(service._client, "chat", chat)
    submission = WorkflowSubmission(
        workflow="adjudication_narration",
        input=AdjudicationWorkflowInput(
            state=AdjudicationState(prompt="Act"),
            voice=VoiceContract(
                tone="neutral",
                dm_persona="classic_dm",
                verbosity="normal",
                sensory_focus="balanced",
                consequence_level="moderate",
            ),
        ).model_dump(mode="json"),
    )

    try:
        service.submit_workflow(submission)
    finally:
        asyncio.run(service.shutdown())

    assert [model for model, _messages in calls] == ["verifier", "active"]


def test_every_attempt_uses_common_redacted_trace_shape():
    traces = []
    provider = RecordingProvider([RuntimeError("secret prompt leaked"), "safe"])
    executor = WorkflowExecutor(provider, trace=traces.append)
    submission = WorkflowSubmission(
        workflow="plain_chat",
        input={"messages": [{"role": "user", "content": "secret prompt"}]},
    )
    workflow = resolve_workflow(submission)
    workflow.steps[0].declaration.retries = 1
    committed = []

    executor.execute(workflow, submission, commit=committed.append)

    assert len(traces) == 4
    assert [trace.state for trace in traces] == ["running", "failed", "running", "succeeded"]
    for trace in traces:
        assert trace.workflow == "plain_chat"
        assert trace.step == "plain_chat.generate"
        assert trace.generation == 1
        assert trace.attempt in {1, 2}
        assert trace.started_at > 0
        assert trace.duration_ms >= 0
    assert traces[1].error is not None
    assert traces[1].error.type == "RuntimeError"
    assert "secret prompt" not in str(traces)
    assert committed == [PlainChatOutput(text="safe")]
    assert [role for role, _messages in provider.calls] == [
        InferenceRole.NARRATION,
        InferenceRole.NARRATION,
    ]


def test_single_active_fifo_and_only_three_waiting(monkeypatch):
    from app.services.inference_service import MAX_QUEUE_SIZE

    assert MAX_QUEUE_SIZE == 3
    service = make_stub_service()
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    release = threading.Event()
    started = threading.Event()
    active = 0
    max_active = 0
    order = []

    def stream(messages, **kwargs):
        nonlocal active, max_active
        active += 1
        max_active = max(max_active, active)
        started.set()
        release.wait(timeout=2)
        try:
            yield "reply"
        finally:
            active -= 1
            order.append(messages[-1]["content"])

    monkeypatch.setattr(service._client, "chat_stream", stream)
    try:
        for index in range(5):
            store.create_message(
                "s1",
                f"m{index}",
                {"role": "user", "content": str(index)},
            )
        assert service.enqueue(session_id="s1", message_id="m0", prompt="0", store=store)
        assert started.wait(timeout=1)
        assert service.enqueue(session_id="s1", message_id="m1", prompt="1", store=store)
        assert service.enqueue(session_id="s1", message_id="m2", prompt="2", store=store)
        assert service.enqueue(session_id="s1", message_id="m3", prompt="3", store=store)
        assert service.enqueue(session_id="s1", message_id="m4", prompt="4", store=store) is False
        assert service.queue_position(None) == 3
        release.set()
        wait_idle(service)

        assert max_active == 1
        assert order == ["0", "1", "2", "3"]
        assert store.get_message("s1", "m4")["status"] == "error"
    finally:
        release.set()
        asyncio.run(service.shutdown())
        store.close()


def test_failure_retries_and_success_commit_atomically_once():
    traces = []
    commits = []
    provider = RecordingProvider(["answer"])
    executor = WorkflowExecutor(provider, trace=traces.append)
    submission = WorkflowSubmission(
        workflow="plain_chat",
        input={"messages": [{"role": "user", "content": "question"}]},
    )
    workflow = resolve_workflow(submission)

    result = executor.execute(workflow, submission, commit=commits.append)

    assert result == PlainChatOutput(text="answer")
    assert commits == [result]
    assert not hasattr(executor, "resume")
    assert not hasattr(executor, "checkpoint")


def test_failure_between_generations_never_commits():
    provider = RecordingProvider(["first", RuntimeError("second")])
    executor = WorkflowExecutor(provider)
    submission = WorkflowSubmission(
        workflow="plain_chat",
        input={"messages": [{"role": "user", "content": "question"}]},
    )
    workflow = resolve_workflow(submission)
    workflow.steps[0].declaration.generations = 2
    commits = []

    with pytest.raises(RuntimeError, match="second"):
        executor.execute(workflow, submission, commit=commits.append)

    assert commits == []


def test_failure_in_a_later_step_never_commits():
    submission = WorkflowSubmission(
        workflow="plain_chat",
        input={"messages": [{"role": "user", "content": "question"}]},
    )
    workflow = resolve_workflow(submission)
    first = workflow.steps[0]

    def second_step(value, provider, emit_token, role):
        return PlainChatOutput(
            text=provider.chat(
                [{"role": "user", "content": value.text}],
                emit_token,
                role=role,
            )
        )

    workflow = replace(
        workflow,
        steps=(
            first,
            RegisteredStep(
                declaration=StepDeclaration(
                    name="plain_chat.generate",
                    role=InferenceRole.NARRATION,
                    retries=0,
                ),
                input_type=PlainChatOutput,
                output_type=PlainChatOutput,
                run=second_step,
            ),
        ),
    )
    committed = []
    executor = WorkflowExecutor(RecordingProvider(["first", RuntimeError("second")]))

    with pytest.raises(RuntimeError, match="second"):
        executor.execute(workflow, submission, commit=committed.append)

    assert committed == []


def test_queue_can_hold_three_waiting_jobs_in_fifo_order():
    from queue import Queue

    from app.services.inference_service import InferenceJob

    queue: Queue[InferenceJob] = Queue(maxsize=3)
    for index in range(3):
        queue.put(
            InferenceJob(
                session_id="s1",
                message_id=f"m{index}",
                prompt=str(index),
                store=object(),
            )
        )

    assert [queue.get_nowait().message_id for _ in range(3)] == ["m0", "m1", "m2"]


def test_remaining_one_generation_paths_use_registered_submission(monkeypatch):
    service = make_stub_service()
    replies = [
        "monster reply",
        """```json
{"explanation":"Take the bounded action.","plan":{"actor_id":"hero","ruleset":"5.5e","steps":[{"kind":"action","action_id":"attack"}]}}
```""",
        '```json\n{"narration":"The lantern gutters."}\n```',
    ]
    monkeypatch.setattr(service._client, "chat", lambda messages, **kwargs: replies.pop(0))
    original_resolve = inference_service_module.resolve_workflow
    resolved = []

    def recording_resolve(submission):
        resolved.append(submission.workflow)
        return original_resolve(submission)

    monkeypatch.setattr(inference_service_module, "resolve_workflow", recording_resolve)
    subscriptions = {
        message_id: service.subscribe(message_id, include_traces=True)
        for message_id in ("monster-message", "planner-message", "narrate-message")
    }
    try:
        monster_ctx = {
            "inference": service,
            "reference": {"creatures": []},
            "message_id": "monster-message",
        }
        monster_result = monster.run(
            "Unknown horror",
            {**monster_ctx, "services": build_tool_services(monster_ctx)},
        )
        planner_result = TurnPlanGuide(inference=service).plan(
            "I attack", message_id="planner-message"
        )
        narrate_ctx = {"inference": service, "message_id": "narrate-message"}
        narration_result = narrate.run(
            "the lantern gutters",
            {**narrate_ctx, "services": build_tool_services(narrate_ctx)},
        )
    finally:
        asyncio.run(service.shutdown())

    assert resolved == ["plain_chat", "plain_chat", "adjudication_narration"]
    assert monster_result == {
        "text": "monster reply",
        "meta": {"tool": "monster", "source": "training", "creature_ids": []},
    }
    assert planner_result.plan is not None
    assert narration_result == {
        "text": "The lantern gutters.",
        "meta": {"tool": "narrate"},
    }
    for message_id in ("monster-message", "planner-message"):
        assert [event.kind for event in subscriptions[message_id].drain()] == [
            "trace",
            "token",
            "trace",
        ]
    assert [event.kind for event in subscriptions["narrate-message"].drain()] == [
        "trace",
        "trace",
        "trace",
        "token",
        "trace",
    ]


def test_remaining_one_generation_paths_preserve_failure_contracts(monkeypatch):
    service = make_stub_service()
    monkeypatch.setattr(
        service._client,
        "chat",
        lambda messages, **kwargs: (_ for _ in ()).throw(RuntimeError("model unavailable")),
    )
    try:
        with pytest.raises(RuntimeError, match="model unavailable"):
            monster_ctx = {"inference": service, "reference": {"creatures": []}}
            monster.run(
                "Unknown horror",
                {**monster_ctx, "services": build_tool_services(monster_ctx)},
            )

        fallback = TurnPlanGuide(inference=service).plan("I attack")
        assert fallback.plan is None
        assert fallback.retryable is True
    finally:
        asyncio.run(service.shutdown())


def test_no_state_narration_failure_uses_legacy_fallback_and_live_trace(monkeypatch):
    service = make_stub_service()
    subscriber = service.subscribe("narrate-fallback", include_traces=True)
    monkeypatch.setattr(
        service._client,
        "chat",
        lambda messages, **kwargs: (_ for _ in ()).throw(RuntimeError("model unavailable")),
    )

    try:
        narrate_ctx = {"inference": service, "message_id": "narrate-fallback"}
        result = narrate.run(
            "the lantern gutters",
            {**narrate_ctx, "services": build_tool_services(narrate_ctx)},
        )
    finally:
        asyncio.run(service.shutdown())

    assert result == {
        "text": "Partial: No bounded roll or outcome evidence was available.",
        "meta": {"tool": "narrate"},
    }
    events = subscriber.drain()
    assert [event.kind for event in events] == ["trace"] * 6
    assert [event.trace["state"] for event in events] == [
        "running",
        "succeeded",
        "running",
        "failed",
        "running",
        "failed",
    ]
