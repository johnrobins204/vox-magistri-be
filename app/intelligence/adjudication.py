from __future__ import annotations

import copy
import math
import re
from typing import Any, TypeVar

from pydantic import BaseModel, ValidationError

from app.constants import BUDGETS
from app.schemas.adjudication import (
    AdjudicationContractError,
    AdjudicationOutcome,
    AdjudicationState,
    NarratorOutcome,
    parse_adjudication_json,
)

_ContractModel = TypeVar("_ContractModel", bound=BaseModel)


def _parse_fenced_json(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def parse_adjudicator_output(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(text, AdjudicationOutcome)


def parse_narrator_output(text: str) -> NarratorOutcome:
    return _parse_fenced_json(text, NarratorOutcome)


def _reject_non_json(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def _normalize_prompt_and_intent(
    prompt: str | dict[str, Any],
    player_intent: Any,
) -> tuple[str, Any]:
    if isinstance(prompt, dict):
        return "", prompt if player_intent is None else player_intent
    if isinstance(prompt, str):
        return prompt, player_intent
    raise ValueError("prompt must be a string")


def _copy_optional_dict(value: dict[str, Any] | None, name: str) -> dict[str, Any]:
    if value is None:
        return {}
    copied = copy.deepcopy(value)
    if not isinstance(copied, dict):
        raise ValueError(f"{name} must be a dictionary or None" if name in {"encounter", "character"} else f"{name} must be a dictionary")
    return copied


def _copy_action_evidence(action_evidence: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
    if action_evidence is None:
        return []
    if not isinstance(action_evidence, list):
        raise ValueError("action_evidence must be a list")
    evidence_copy = copy.deepcopy(action_evidence)
    if len(evidence_copy) > BUDGETS.max_evidence_items:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")
    return evidence_copy


def assemble_adjudication_state(  # noqa: PLR0913
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    prompt_text, normalized_intent = _normalize_prompt_and_intent(prompt, player_intent)
    committed_copy = _copy_optional_dict(committed_turn, "committed_turn")
    evidence_copy = _copy_action_evidence(action_evidence)
    encounter_copy = _copy_optional_dict(encounter, "encounter")
    character_copy = _copy_optional_dict(character, "character")
    intent_copy = {} if normalized_intent is None else copy.deepcopy(normalized_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def assemble_last_turn_adjudication_state(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


__all__ = [
    "AdjudicationContractError",
    "assemble_adjudication_state",
    "assemble_last_turn_adjudication_state",
    "parse_adjudicator_output",
    "parse_narrator_output",
]
