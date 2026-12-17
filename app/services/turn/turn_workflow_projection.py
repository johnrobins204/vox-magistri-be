from __future__ import annotations

import copy
from datetime import date, datetime
from typing import Any

from pydantic import BaseModel


def json_snapshot(value: Any) -> Any:
    if isinstance(value, datetime | date):
        return value.isoformat()
    if isinstance(value, dict):
        return {str(key): json_snapshot(item) for key, item in value.items()}
    if isinstance(value, list | tuple):
        return [json_snapshot(item) for item in value]
    if value is None or isinstance(value, str | int | float | bool):
        return value
    if isinstance(value, BaseModel):
        return json_snapshot(value.model_dump(mode="json"))
    return str(value)


def committed_display_text(turn: dict[str, Any]) -> str:
    parts: list[str] = []
    prompt = turn.get("prompt")
    if isinstance(prompt, str) and prompt:
        parts.append(prompt)

    seen: list[str] = []

    def append_result_text(result: Any) -> None:
        if not isinstance(result, dict):
            return
        text = result.get("text")
        if isinstance(text, str) and text and text not in seen:
            seen.append(text)
            parts.append(text)

    for key in ("tool_results", "outcomes"):
        items = turn.get(key)
        if isinstance(items, list):
            for item in items:
                if isinstance(item, dict):
                    append_result_text(item.get("result"))
    return "\n".join(parts)


def committed_display_result(  # noqa: PLR0913
    committed: dict[str, Any],
    *,
    status: str,
    narration: dict[str, Any] | None = None,
    declaration_message_id: str | None = None,
    reply_message_id: str | None = None,
    display_error: str | None = None,
) -> dict[str, Any]:
    turn = committed.get("turn")
    if not isinstance(turn, dict):
        turn = {}
    raw_outcomes = turn.get("outcomes")
    outcomes = copy.deepcopy(raw_outcomes) if isinstance(raw_outcomes, list) else []
    plan = turn.get("plan")
    raw_steps = plan.get("steps") if isinstance(plan, dict) else None
    steps = raw_steps if isinstance(raw_steps, list) else []
    completed_ids = [
        str(outcome["step_id"])
        for outcome in outcomes
        if isinstance(outcome, dict)
        and outcome.get("status") == "completed"
        and outcome.get("step_id") is not None
    ]
    rejected_ids = [
        str(outcome["step_id"])
        for outcome in outcomes
        if isinstance(outcome, dict)
        and outcome.get("status") != "completed"
        and outcome.get("step_id") is not None
    ]
    return {
        "action_result": {"text": " ".join(completed_ids)},
        "narration": copy.deepcopy(narration),
        "advanced": bool(
            any(isinstance(step, dict) and step.get("kind") == "end-turn" for step in steps)
        ),
        "encounter": None,
        "remaining_encounter": None,
        "declaration_message_id": declaration_message_id,
        "reply_message_id": reply_message_id,
        "status": status,
        "display_error": display_error,
        "retryable": status == "display_failed",
        "committed": True,
        "committed_turn": copy.deepcopy(committed),
        "outcomes": outcomes,
        "action_evidence": copy.deepcopy(outcomes),
        "completed_ids": completed_ids,
        "rejected_ids": rejected_ids,
    }


def replay_committed_result(
    committed: dict[str, Any],
    *,
    identity: str,
    draft_id: str,
    revision: int,
) -> dict[str, Any]:
    turn = committed.get("turn")
    turn = turn if isinstance(turn, dict) else {}
    raw_outcomes = turn.get("outcomes")
    outcomes = copy.deepcopy(raw_outcomes) if isinstance(raw_outcomes, list) else []
    receipt = committed.get("receipt")
    receipt_data = copy.deepcopy(receipt) if isinstance(receipt, dict) else None
    if receipt_data is None:
        receipt_data = {
            "identity": f"receipt:{identity}",
            "turn_identity": identity,
            "message_id": None,
            "final_intent_message_id": None,
        }
    receipt_identity = receipt_data.get("identity") or f"receipt:{identity}"
    return {
        "action_result": {
            "text": " ".join(
                outcome["step_id"]
                for outcome in outcomes
                if isinstance(outcome, dict) and outcome.get("step_id")
            )
        },
        "narration": None,
        "advanced": False,
        "encounter": turn.get("encounter"),
        "remaining_encounter": turn.get("encounter"),
        "declaration_message_id": receipt_data.get("final_intent_message_id"),
        "reply_message_id": receipt_data.get("message_id"),
        "status": "success",
        "display_error": None,
        "retryable": False,
        "committed": True,
        "committed_turn": copy.deepcopy(committed),
        "receipt": receipt_data,
        "receipt_identity": receipt_identity,
        "outcomes": outcomes,
        "action_evidence": copy.deepcopy(outcomes),
        "completed_ids": [
            outcome["step_id"]
            for outcome in outcomes
            if isinstance(outcome, dict) and outcome.get("step_id")
        ],
        "rejected_ids": [],
    }


__all__ = [
    "committed_display_result",
    "committed_display_text",
    "json_snapshot",
    "replay_committed_result",
]
