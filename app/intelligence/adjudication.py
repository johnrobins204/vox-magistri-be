from __future__ import annotations

import copy
import math
import re
from typing import Any, TypeVar

from pydantic import BaseModel, TypeAdapter, ValidationError

from app.schemas.adjudication import (
    AdjudicationContractError,
    AdjudicationOutcome,
    AdjudicationState,
    NarratorOutcome,
    parse_adjudication_json,
)
from app.schemas.mutations import CharacterMutation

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


parse_adjudicator_json = parse_adjudicator_output
parse_narrator_json = parse_narrator_output
parse_adjudication_output = parse_adjudicator_output
parse_contract_json = parse_adjudicator_output
parse_fenced_json = _parse_fenced_json

_MUTATION_ADAPTER = TypeAdapter(CharacterMutation)


def proposed_character_mutations(outcome: AdjudicationOutcome) -> list[dict[str, object]]:
    proposals: list[dict[str, object]] = []
    for consequence in outcome.consequences:
        consequence_type = consequence.type.strip().lower()
        amount = consequence.value
        if isinstance(amount, float) and amount.is_integer():
            amount = int(amount)

        payload: dict[str, object] = {}
        target = consequence.target
        if consequence_type in {"damage", "hp_damage", "hp_loss"}:
            payload = {
                "kind": "damage",
                "amount": amount,
                **({"participant_id": target} if target else {}),
            }
        elif consequence_type in {"heal", "healing", "hp_gain"}:
            payload = {
                "kind": "heal",
                "amount": amount,
                **({"participant_id": target} if target else {}),
            }
        elif consequence_type == "temp_hp":
            payload = {
                "kind": "temp_hp",
                "amount": amount,
                **({"participant_id": target} if target else {}),
            }
        elif consequence_type in {"condition", "condition_add", "condition_gain"}:
            payload = {
                "kind": "condition_add",
                "condition": consequence.detail,
                **({"participant_id": target} if target else {}),
            }
        elif consequence_type in {"condition_remove", "condition_loss"}:
            payload = {
                "kind": "condition_remove",
                "condition": consequence.detail,
                **({"participant_id": target} if target else {}),
            }

        if payload:
            try:
                proposals.append(
                    _MUTATION_ADAPTER.validate_python(payload).model_dump(
                        mode="json", exclude_none=True
                    )
                )
            except ValidationError:
                continue
    return proposals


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


def assemble_adjudication_state(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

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


assemble_explicit_last_turn_state = assemble_last_turn_adjudication_state


__all__ = [
    "AdjudicationContractError",
    "assemble_adjudication_state",
    "assemble_last_turn_adjudication_state",
    "assemble_explicit_last_turn_state",
    "parse_adjudicator_json",
    "parse_adjudicator_output",
    "parse_adjudication_output",
    "parse_contract_json",
    "parse_fenced_json",
    "parse_narrator_json",
    "parse_narrator_output",
    "proposed_character_mutations",
]
