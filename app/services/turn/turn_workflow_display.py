from __future__ import annotations

import copy
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class CommitPayloadInput:
    draft_id: str
    revision: int
    prompt: str
    dialogue: str | None = None
    plan: dict[str, Any] | None = None
    outcomes: list[dict[str, Any]] | None = None
    tool_results: list[dict[str, Any]] | None = None
    pending_effects: list[dict[str, Any]] | None = None
    character: dict[str, Any] | None = None
    encounter: dict[str, Any] | None = None
    economy: dict[str, Any] | None = None
    audit: dict[str, Any] | None = None

    @classmethod
    def from_payload(
        cls,
        input_data: CommitPayloadInput | None = None,
        kwargs: dict[str, Any] | None = None,
    ) -> CommitPayloadInput:
        if input_data is not None and not kwargs:
            return input_data
        merged: dict[str, Any] = {}
        if input_data is not None:
            merged = {
                "draft_id": input_data.draft_id,
                "revision": input_data.revision,
                "prompt": input_data.prompt,
                "dialogue": input_data.dialogue,
                "plan": input_data.plan,
                "outcomes": input_data.outcomes,
                "tool_results": input_data.tool_results,
                "pending_effects": input_data.pending_effects,
                "character": input_data.character,
                "encounter": input_data.encounter,
                "economy": input_data.economy,
                "audit": input_data.audit,
            }
        if kwargs:
            merged.update(kwargs)
        return cls(**merged)


def build_commit_payload(
    input_data: CommitPayloadInput | None = None,
    **kwargs: Any,
) -> dict[str, Any]:
    spec = CommitPayloadInput.from_payload(input_data, kwargs)
    draft_id = spec.draft_id
    revision = spec.revision
    prompt = spec.prompt
    dialogue = spec.dialogue
    plan = spec.plan or {}
    outcomes = spec.outcomes or []
    tool_results = spec.tool_results or []
    pending_effects = spec.pending_effects or []
    character = spec.character
    encounter = spec.encounter
    economy = spec.economy
    audit = spec.audit
    identity = f"{draft_id}:{revision}"
    final_intent_content = prompt
    if isinstance(dialogue, str) and dialogue:
        final_intent_content = "\n".join(part for part in (prompt, dialogue) if part)
    prepared_turn = {
        "draft_id": draft_id,
        "revision": revision,
        "identity": identity,
        "prompt": prompt,
        "plan": copy.deepcopy(plan),
        "outcomes": copy.deepcopy(outcomes),
        "tool_results": copy.deepcopy(tool_results),
        "pending_effects": copy.deepcopy(pending_effects),
    }
    receipt_identity = f"receipt:{identity}"
    payload: dict[str, Any] = {
        "draft_id": draft_id,
        "revision": revision,
        "identity": identity,
        "prepared_turn": prepared_turn,
        "final_intent": {"content": final_intent_content, "meta": {"turn_identity": identity}},
        "receipt": {
            "identity": receipt_identity,
            "turn_identity": identity,
            "content": f"Committed turn {identity}: mechanical receipt",
            "evidence": {
                "identity": identity,
                "draft_id": draft_id,
                "revision": revision,
                "outcomes": copy.deepcopy(outcomes),
                "completed_ids": [
                    outcome["step_id"] for outcome in outcomes if isinstance(outcome, dict)
                ],
            },
        },
    }
    if character is not None:
        payload["character"] = copy.deepcopy(character)
    if encounter is not None:
        payload["encounter"] = copy.deepcopy(encounter)
    if economy is not None:
        payload["economy"] = copy.deepcopy(economy)
    if audit is not None:
        payload["audit"] = copy.deepcopy(audit)
    return payload


def mark_committed_effects(
    tool_results: list[dict[str, Any]],
    outcomes: list[dict[str, Any]],
) -> None:
    for item in tool_results:
        result = item.get("result")
        meta = result.get("meta") if isinstance(result, dict) else None
        pending = meta.get("pending_effect") if isinstance(meta, dict) else None
        if isinstance(pending, dict):
            item["result"] = {
                **result,
                "meta": {
                    **meta,
                    "committed": True,
                    "committed_effect": pending,
                    "pending_effect": None,
                },
            }
    for outcome in outcomes:
        result = outcome.get("result")
        meta = result.get("meta") if isinstance(result, dict) else None
        pending = meta.get("pending_effect") if isinstance(meta, dict) else None
        if isinstance(pending, dict):
            outcome["result"] = {
                **result,
                "meta": {
                    **meta,
                    "committed": True,
                    "committed_effect": pending,
                    "pending_effect": None,
                },
            }


def committed_success_result(  # noqa: PLR0913
    *,
    outcomes: list[dict[str, Any]],
    steps: list[Any],
    encounter: dict[str, Any] | None,
    committed: dict[str, Any],
    receipt: dict[str, Any] | None,
    identity: str,
) -> dict[str, Any]:
    receipt_data = copy.deepcopy(receipt)
    ids = [outcome["step_id"] for outcome in outcomes if isinstance(outcome, dict)]
    return {
        "action_result": {"text": " ".join(ids)},
        "narration": None,
        "advanced": bool(
            any(
                step.get("kind") == "end-turn" if isinstance(step, dict) else False
                for step in steps
            )
        ),
        "encounter": copy.deepcopy(encounter),
        "remaining_encounter": copy.deepcopy(encounter),
        "declaration_message_id": (
            receipt_data.get("final_intent_message_id") if receipt_data else None
        ),
        "reply_message_id": receipt_data.get("message_id") if receipt_data else None,
        "status": "success",
        "display_error": None,
        "retryable": False,
        "committed": True,
        "committed_turn": copy.deepcopy(committed),
        "receipt": receipt_data,
        "receipt_identity": receipt_data.get("identity") if receipt_data else f"receipt:{identity}",
        "outcomes": copy.deepcopy(outcomes),
        "action_evidence": copy.deepcopy(outcomes),
        "completed_ids": copy.deepcopy(ids),
        "rejected_ids": [],
    }


__all__ = [
    "build_commit_payload",
    "committed_success_result",
    "mark_committed_effects",
]
