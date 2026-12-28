"""Registered ephemeral workflow steps for `/rules` misses and fallbacks."""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.intelligence.prompts import build_query_expansion_prompt, build_rules_prompt
from app.type_defs import InferenceRole

MAX_EXPANSION_TERMS = 5
MAX_EXPANSION_TERM_CHARS = 80


class _RulesWorkflowContract(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class RulesQueryExpansionInput(_RulesWorkflowContract):
    question: str = Field(min_length=1)

    @field_validator("question")
    @classmethod
    def trim_question(cls, value: str) -> str:
        question = value.strip()
        if not question:
            raise ValueError("question must not be blank")
        return question


class RulesQueryExpansionOutput(_RulesWorkflowContract):
    terms: list[str] = Field(default_factory=list, max_length=MAX_EXPANSION_TERMS)


class RulesTrainingFallbackInput(_RulesWorkflowContract):
    question: str = Field(min_length=1)

    @field_validator("question")
    @classmethod
    def trim_question(cls, value: str) -> str:
        question = value.strip()
        if not question:
            raise ValueError("question must not be blank")
        return question


class RulesTrainingFallbackOutput(_RulesWorkflowContract):
    text: str = Field(min_length=1)


class RulesChatProvider(Protocol):
    def chat(
        self,
        messages: list[dict[str, str]],
        emit_token: Callable[[str], None],
        *,
        role: InferenceRole,
    ) -> str: ...


def _parse_expansion_terms(value: str) -> list[str]:
    terms: list[str] = []
    for raw in value.split(","):
        term = raw.strip().lower()
        if not term or len(term) > MAX_EXPANSION_TERM_CHARS or term in terms:
            continue
        terms.append(term)
        if len(terms) == MAX_EXPANSION_TERMS:
            break
    return terms


def _query_expansion_step(
    value: BaseModel,
    provider: RulesChatProvider,
    _emit_token: Callable[[str], None],
    role: InferenceRole,
) -> RulesQueryExpansionOutput:
    step_input = RulesQueryExpansionInput.model_validate(value)
    text = provider.chat(
        [{"role": "user", "content": build_query_expansion_prompt(step_input.question)}],
        lambda _token: None,
        role=role,
    )
    if not isinstance(text, str):
        raise TypeError("query expansion returned non-text output")
    return RulesQueryExpansionOutput(terms=_parse_expansion_terms(text))


def _query_expansion_fallback(
    value: BaseModel,
    _error: Exception,
) -> RulesQueryExpansionOutput:
    RulesQueryExpansionInput.model_validate(value)
    return RulesQueryExpansionOutput()


def _training_fallback_step(
    value: BaseModel,
    provider: RulesChatProvider,
    emit_token: Callable[[str], None],
    role: InferenceRole,
) -> RulesTrainingFallbackOutput:
    step_input = RulesTrainingFallbackInput.model_validate(value)
    text = provider.chat(
        [{"role": "user", "content": build_rules_prompt(step_input.question, [])}],
        lambda _token: None,
        role=role,
    )
    if not isinstance(text, str) or not text.strip():
        raise ValueError("training fallback returned empty output")
    output = RulesTrainingFallbackOutput(text=text.rstrip())
    emit_token(output.text)
    return output


__all__ = [
    "RulesQueryExpansionInput",
    "RulesQueryExpansionOutput",
    "RulesTrainingFallbackInput",
    "RulesTrainingFallbackOutput",
    "_query_expansion_fallback",
    "_query_expansion_step",
    "_training_fallback_step",
]
