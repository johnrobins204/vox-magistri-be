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


class WorkflowProvider(Protocol):
    def chat(
        self,
        messages: list[dict[str, str]],
        emit_token: Callable[[str], None],
    ) -> str: ...


StepRunner = Callable[[BaseModel, WorkflowProvider, Callable[[str], None]], BaseModel]


@dataclass(frozen=True)
class RegisteredStep:
    declaration: StepDeclaration
    input_type: type[BaseModel]
    output_type: type[BaseModel]
    run: StepRunner


@dataclass(frozen=True)
class RegisteredWorkflow:
    name: str
    steps: tuple[RegisteredStep, ...]


def _plain_chat_step(
    value: BaseModel,
    provider: WorkflowProvider,
    *,
    emit_token: Callable[[str], None],
) -> PlainChatOutput:
    chat_input = PlainChatInput.model_validate(value)
    messages = [message.model_dump() for message in chat_input.messages]
    return PlainChatOutput(text=provider.chat(messages, emit_token))


def _plain_chat_runner(
    value: BaseModel,
    provider: WorkflowProvider,
    emit_token: Callable[[str], None],
) -> PlainChatOutput:
    return _plain_chat_step(value, provider, emit_token=emit_token)


_STEP_DEFINITIONS: dict[str, tuple[type[BaseModel], type[BaseModel], StepRunner]] = {
    "plain_chat.generate": (PlainChatInput, PlainChatOutput, _plain_chat_runner),
}
STEP_REGISTRY = MappingProxyType(_STEP_DEFINITIONS)

_WORKFLOW_DEFINITIONS: dict[str, tuple[StepDeclaration, ...]] = {
    "plain_chat": (StepDeclaration(name="plain_chat.generate"),),
}
WORKFLOW_REGISTRY = MappingProxyType(_WORKFLOW_DEFINITIONS)


def resolve_workflow(source: WorkflowSubmission | StepDeclaration) -> RegisteredWorkflow:
    """Resolve only closed, repository-owned declarations."""
    if isinstance(source, StepDeclaration):
        registered = STEP_REGISTRY.get(source.name)
        if registered is None:
            raise KeyError(source.name)
        input_type, output_type, runner = registered
        return RegisteredWorkflow(
            name="",
            steps=(
                RegisteredStep(
                    declaration=source.model_copy(deep=True),
                    input_type=input_type,
                    output_type=output_type,
                    run=runner,
                ),
            ),
        )
    declarations = WORKFLOW_REGISTRY.get(source.workflow)
    if declarations is None:
        raise KeyError(source.workflow)
    names = [declaration.name for declaration in declarations]
    if len(names) != len(set(names)):
        raise ValueError(f"duplicate workflow step in {source.workflow!r}")
    steps = []
    for declaration in declarations:
        step = resolve_workflow(declaration).steps[0]
        steps.append(step)
    return RegisteredWorkflow(name=source.workflow, steps=tuple(steps))
