"""Typed public and internal contracts for registered inference workflows."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.type_defs import InferenceRole

PUBLIC_WORKFLOW_ERROR = "workflow step failed"


class WorkflowModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ChatMessage(WorkflowModel):
    role: Literal["system", "user", "assistant"]
    content: str


class PlainChatInput(WorkflowModel):
    messages: list[ChatMessage] = Field(default_factory=list)


class PlainChatOutput(WorkflowModel):
    text: str


class StepDeclaration(WorkflowModel):
    name: str
    role: InferenceRole
    generations: int = Field(default=1, ge=1, le=3)
    retries: int = Field(default=0, ge=0, le=3)


class WorkflowSubmission(WorkflowModel):
    workflow: Literal[
        "plain_chat",
        "adjudication_narration",
        "rules_query_expansion",
        "rules_training_fallback",
    ]
    input: dict[str, object] = Field(default_factory=dict)


class NormalizedWorkflowError(WorkflowModel):
    type: str
    message: str


class WorkflowTrace(WorkflowModel):
    workflow: Literal[
        "plain_chat",
        "adjudication_narration",
        "rules_query_expansion",
        "rules_training_fallback",
    ]
    step: str
    generation: int = Field(ge=1, le=3)
    attempt: int = Field(ge=1, le=4)
    state: Literal["running", "succeeded", "failed"]
    started_at: float
    finished_at: float
    duration_ms: int = Field(ge=0)
    error: NormalizedWorkflowError | None = None
