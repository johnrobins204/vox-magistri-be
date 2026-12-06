from __future__ import annotations

import json
import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class _FrozenContract(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True, str_strip_whitespace=True)


class AdjudicationConsequence(_FrozenContract):
    type: str = Field(..., min_length=1, max_length=40)
    target: str | None = Field(default=None, min_length=1, max_length=64)
    value: int | float | None = None
    detail: str | None = Field(default=None, max_length=500)


class ProposedCharacterConsequence(_FrozenContract):
    character_id: str = Field(..., min_length=1, max_length=64)
    detail: str = Field(..., min_length=1, max_length=500)


class AdjudicationOutcome(_FrozenContract):
    outcome: Literal["success", "fail", "partial"]
    reason: str | None = Field(default=None, max_length=1000)
    targets: list[str] = Field(default_factory=list, max_length=20)
    consequences: list[AdjudicationConsequence] = Field(default_factory=list, max_length=20)
    notes: str | None = Field(default=None, max_length=1000)


_JSON_FENCE = re.compile(r"\A[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*\Z", re.S)


class AdjudicationContractError(ValueError):
    pass


def parse_adjudication_json(text: str) -> AdjudicationOutcome:
    if not isinstance(text, str):
        raise AdjudicationContractError("adjudication output must be a string")
    match = _JSON_FENCE.fullmatch(text)
    payload = match.group(1) if match else text.strip()
    try:
        value = json.loads(
            payload,
            parse_constant=lambda constant: (_ for _ in ()).throw(
                ValueError(f"invalid JSON constant: {constant}")
            ),
        )
        if not isinstance(value, dict):
            raise ValueError("adjudication output must be one object")
        return AdjudicationOutcome.model_validate_json(json.dumps(value))
    except (json.JSONDecodeError, ValueError, ValidationError) as exc:
        raise AdjudicationContractError("invalid adjudication output") from exc


class NarratorOutcome(_FrozenContract):
    narration: str = Field(..., min_length=1, max_length=4000)


class AdjudicationState(_FrozenContract):
    prompt: str = Field(default="", max_length=4000)
    player_intent: object = Field(default_factory=dict)
    committed_turn: dict[str, object] = Field(default_factory=dict)
    action_evidence: list[dict[str, object]] = Field(default_factory=list, max_length=20)
    encounter: dict[str, object] = Field(default_factory=dict)
    character: dict[str, object] = Field(default_factory=dict)


class PipelineResult(_FrozenContract):
    adjudication: AdjudicationOutcome
    narrator: NarratorOutcome


__all__ = [
    "AdjudicationConsequence",
    "AdjudicationContractError",
    "AdjudicationOutcome",
    "AdjudicationState",
    "NarratorOutcome",
    "PipelineResult",
    "ProposedCharacterConsequence",
    "parse_adjudication_json",
]
