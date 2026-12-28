"""Closed registry for coded inference workflow steps."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from types import MappingProxyType
from typing import Protocol

from pydantic import BaseModel

from app.intelligence.workflows.contracts import (
    PlainChatInput,
    PlainChatOutput,
    StepDeclaration,
    WorkflowSubmission,
)
from app.intelligence.workflows.rules import (
    RulesQueryExpansionInput,
    RulesQueryExpansionOutput,
    RulesTrainingFallbackInput,
    RulesTrainingFallbackOutput,
    _query_expansion_fallback,
    _query_expansion_step,
    _training_fallback_step,
)
from app.services.adjudication_pipeline import (
    AdjudicationStepOutput,
    AdjudicationWorkflowInput,
    PipelineResult,
    _adjudication_fallback,
    _adjudication_step,
    _narration_fallback,
    _narration_step,
)
from app.type_defs import InferenceRole


class WorkflowProvider(Protocol):
    def chat(
        self,
        messages: list[dict[str, str]],
        emit_token: Callable[[str], None],
        *,
        role: InferenceRole,
    ) -> str: ...


StepRunner = Callable[
    [BaseModel, WorkflowProvider, Callable[[str], None], InferenceRole],
    BaseModel,
]
StepFallback = Callable[[BaseModel, Exception], BaseModel]


@dataclass(frozen=True)
class RegisteredStep:
    declaration: StepDeclaration
    input_type: type[BaseModel]
    output_type: type[BaseModel]
    run: StepRunner
    fallback: StepFallback | None = None


@dataclass(frozen=True)
class RegisteredWorkflow:
    name: str
    steps: tuple[RegisteredStep, ...]


def _plain_chat_step(
    value: BaseModel,
    provider: WorkflowProvider,
    *,
    emit_token: Callable[[str], None],
    role: InferenceRole,
) -> PlainChatOutput:
    chat_input = PlainChatInput.model_validate(value)
    messages = [message.model_dump() for message in chat_input.messages]
    return PlainChatOutput(text=provider.chat(messages, emit_token, role=role))


def _plain_chat_runner(
    value: BaseModel,
    provider: WorkflowProvider,
    emit_token: Callable[[str], None],
    role: InferenceRole,
) -> PlainChatOutput:
    return _plain_chat_step(
        value,
        provider,
        emit_token=emit_token,
        role=role,
    )


_STEP_DEFINITIONS: dict[
    str,
    tuple[type[BaseModel], type[BaseModel], StepRunner, StepFallback | None],
] = {
    "plain_chat.generate": (PlainChatInput, PlainChatOutput, _plain_chat_runner, None),
    "adjudication.adjudicate": (
        AdjudicationWorkflowInput,
        AdjudicationStepOutput,
        _adjudication_step,
        _adjudication_fallback,
    ),
    "adjudication.narrate": (
        AdjudicationStepOutput,
        PipelineResult,
        _narration_step,
        _narration_fallback,
    ),
    "rules.query_expansion": (
        RulesQueryExpansionInput,
        RulesQueryExpansionOutput,
        _query_expansion_step,
        _query_expansion_fallback,
    ),
    "rules.training_fallback": (
        RulesTrainingFallbackInput,
        RulesTrainingFallbackOutput,
        _training_fallback_step,
        None,
    ),
}
STEP_REGISTRY = MappingProxyType(_STEP_DEFINITIONS)

_WORKFLOW_DEFINITIONS: dict[str, tuple[StepDeclaration, ...]] = {
    "plain_chat": (
        StepDeclaration(
            name="plain_chat.generate",
            role=InferenceRole.NARRATION,
        ),
    ),
    "adjudication_narration": (
        StepDeclaration(
            name="adjudication.adjudicate",
            role=InferenceRole.ADJUDICATION,
        ),
        StepDeclaration(
            name="adjudication.narrate",
            role=InferenceRole.NARRATION,
            retries=1,
        ),
    ),
    "rules_query_expansion": (
        StepDeclaration(
            name="rules.query_expansion",
            role=InferenceRole.ADJUDICATION,
            generations=1,
            retries=1,
        ),
    ),
    "rules_training_fallback": (
        StepDeclaration(
            name="rules.training_fallback",
            role=InferenceRole.NARRATION,
            generations=1,
            retries=1,
        ),
    ),
}
WORKFLOW_REGISTRY = MappingProxyType(_WORKFLOW_DEFINITIONS)


def resolve_workflow(source: WorkflowSubmission) -> RegisteredWorkflow:
    """Resolve only a complete, closed, repository-owned workflow submission."""
    declarations = WORKFLOW_REGISTRY.get(source.workflow)
    if declarations is None:
        raise KeyError(source.workflow)
    names = [declaration.name for declaration in declarations]
    if len(names) != len(set(names)):
        raise ValueError(f"duplicate workflow step in {source.workflow!r}")
    steps = []
    for declaration in declarations:
        registered = STEP_REGISTRY.get(declaration.name)
        if registered is None:
            raise KeyError(declaration.name)
        input_type, output_type, runner, fallback = registered
        steps.append(
            RegisteredStep(
                declaration=declaration.model_copy(deep=True),
                input_type=input_type,
                output_type=output_type,
                run=runner,
                fallback=fallback,
            )
        )
    return RegisteredWorkflow(name=source.workflow, steps=tuple(steps))
