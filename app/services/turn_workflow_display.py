from __future__ import annotations

import copy
from typing import Any

from app.intelligence.adjudication import assemble_adjudication_state
from app.services.logger import get_logger
from app.services.turn_workflow_projection import json_snapshot

logger = get_logger(__name__)


def partial_turn_result(
    action_result: Any,
    encounter: dict[str, Any] | None,
    outcomes: list[dict[str, Any]],
    completed_ids: list[str],
    rejected_ids: list[str],
) -> dict[str, Any]:
    return {
        "action_result": action_result,
        "narration": None,
        "advanced": False,
        "encounter": encounter,
        "remaining_encounter": encounter,
        "declaration_message_id": None,
        "reply_message_id": None,
        "status": "partial",
        "outcomes": copy.deepcopy(outcomes),
        "completed_ids": copy.deepcopy(completed_ids),
        "rejected_ids": copy.deepcopy(rejected_ids),
    }


def success_turn_result(
    *,
    action_result: Any,
    narration: dict[str, Any],
    advanced: bool,
    encounter: dict[str, Any] | None,
    declaration_message_id: str,
    reply_message_id: str,
    outcomes: list[dict[str, Any]],
    completed_ids: list[str],
    rejected_ids: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "action_result": copy.deepcopy(action_result),
        "narration": copy.deepcopy(narration),
        "advanced": advanced,
        "encounter": copy.deepcopy(encounter),
        "remaining_encounter": copy.deepcopy(encounter),
        "declaration_message_id": declaration_message_id,
        "reply_message_id": reply_message_id,
        "status": "success",
        "outcomes": copy.deepcopy(outcomes),
        "completed_ids": copy.deepcopy(completed_ids),
        "rejected_ids": copy.deepcopy(rejected_ids or []),
    }


def build_commit_payload(
    *,
    draft_id: str,
    revision: int,
    prompt: str,
    dialogue: str | None,
    plan: dict[str, Any],
    outcomes: list[dict[str, Any]],
    tool_results: list[dict[str, Any]],
    pending_effects: list[dict[str, Any]],
    character: dict[str, Any] | None,
    encounter: dict[str, Any] | None,
    economy: dict[str, Any] | None,
    audit: dict[str, Any] | None,
) -> dict[str, Any]:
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


def committed_success_result(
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


def display_narration(
    session_id: str,
    prompt: str,
    committed: dict[str, Any],
    outcomes: list[dict[str, Any]],
    *,
    tool_service: Any,
    store: Any,
    pipeline: Any | None,
    encounter: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if pipeline is None:
        return tool_service.invoke("narrate", prompt, context={"session_id": session_id})
    if "narrate" not in tool_service.list_tools():
        return tool_service.invoke("narrate", prompt, context={"session_id": session_id})

    encounter_value = encounter
    if encounter_value is None:
        get_encounter = getattr(store, "get_encounter", None)
        if callable(get_encounter):
            encounter_value = get_encounter(session_id)
    character_value = None
    get_character = getattr(store, "get_character", None)
    if callable(get_character):
        character_value = get_character(session_id)

    state = assemble_adjudication_state(
        prompt,
        json_snapshot(committed),
        json_snapshot(outcomes),
        json_snapshot(encounter_value),
        json_snapshot(character_value),
    )
    result = pipeline.run(state)

    if hasattr(result, "metadata"):
        metadata = dict(result.metadata)
    elif isinstance(result, dict):
        metadata = dict(result)
    else:
        metadata = {}

    narrator = getattr(result, "narrator", None)
    if narrator is not None:
        text = getattr(narrator, "narration", None)
    elif isinstance(result, dict):
        narrator_value = result.get("narrator")
        text = (
            narrator_value.get("narration") if isinstance(narrator_value, dict) else narrator_value
        )
    else:
        text = None
    if not isinstance(text, str) or not text:
        raise ValueError("Pipeline returned invalid narration")
    return {"text": text, "meta": metadata}


def save_display_state(
    store: Any,
    session_id: str,
    turn_identity: str,
    *,
    status: str,
    narration: str | None = None,
    display_error: str | None = None,
    retryable: bool = False,
    declaration_message_id: str | None = None,
    reply_message_id: str | None = None,
) -> None:
    save = getattr(store, "save_committed_turn_display", None)
    if not callable(save):
        logger.error("turn.display_state_unavailable", extra={"turn_identity": turn_identity})
        raise RuntimeError("Committed turn display store unavailable")
    try:
        save(
            session_id,
            turn_identity,
            status=status,
            narration=narration,
            display_error=display_error,
            retryable=retryable,
            declaration_message_id=declaration_message_id,
            reply_message_id=reply_message_id,
        )
    except Exception:
        logger.exception(
            "turn.display_state_save_failed",
            extra={"session_id": session_id, "turn_identity": turn_identity, "status": status},
        )
        raise


def record_display_failure(
    store: Any,
    session_id: str,
    turn_identity: str,
    display_error: str,
    *,
    declaration_message_id: str | None = None,
) -> str:
    error = display_error or "committed turn display failed"
    try:
        save_display_state(
            store,
            session_id,
            turn_identity,
            status="display_failed",
            display_error=error,
            retryable=True,
            declaration_message_id=declaration_message_id,
        )
    except Exception as exc:
        return f"{error}; display failure persistence failed: {exc}"
    return error


__all__ = [
    "build_commit_payload",
    "committed_success_result",
    "display_narration",
    "mark_committed_effects",
    "partial_turn_result",
    "record_display_failure",
    "save_display_state",
    "success_turn_result",
]
