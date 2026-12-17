import hashlib
import json
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.schemas.turn import TurnDraft, TurnDraftValidation

_MAX_PAYLOAD_CHARS = 65536
_MAX_RECEIPT_ID_CHARS = 128
_MAX_DISPLAY_ERROR_CHARS = 2000
_DIGEST_HEX_LEN = 24
_AUDIT_FIELD_LIMITS = {"source": 64, "command": 64, "target_type": 32, "target_id": 64, "outcome": 32, "reason": 500}


def deepcopy_json(value: Any) -> Any:
    return None if value is None else json.loads(json.dumps(value))


def parse_ts(value: str) -> datetime:
    ts = datetime.fromisoformat(value)
    return ts if ts.tzinfo is not None else ts.replace(tzinfo=UTC)


def message_from_row(row: Any) -> dict[str, Any]:
    return {
        "id": row["id"],
        "client_message_id": row["client_message_id"],
        "role": row["role"],
        "content": row["content"],
        "status": row["status"],
        "meta": json.loads(row["meta"]),
        "created_at": parse_ts(row["created_at"]),
        "updated_at": parse_ts(row["updated_at"]),
        "canon": row["canon"] is None or bool(row["canon"]),
    }


def entity_from_row(row: Any) -> dict[str, Any]:
    return {
        "id": row["id"],
        "session_id": row["session_id"],
        "kind": row["kind"],
        "name": row["name"],
        "aliases": json.loads(row["aliases"]),
        "notes": row["notes"],
        "status": row["status"],
        "evidence": None if row["evidence"] is None else json.loads(row["evidence"]),
        "created_at": parse_ts(row["created_at"]),
        "updated_at": parse_ts(row["updated_at"]),
    }


def note_from_row(row: Any) -> dict[str, Any]:
    return {
        "id": row["id"],
        "session_id": row["session_id"],
        "title": row["title"],
        "content": row["content"],
        "created_at": parse_ts(row["created_at"]),
        "updated_at": parse_ts(row["updated_at"]),
    }


def audit_from_row(row: Any) -> dict[str, Any]:
    return {
        "id": row["id"],
        "timestamp": parse_ts(row["timestamp"]),
        "source": row["source"],
        "command": row["command"],
        "session_id": row["session_id"],
        "target_type": row["target_type"],
        "target_id": row["target_id"],
        "outcome": row["outcome"],
        "reason": row["reason"],
    }


def committed_turn_from_row(row: Any) -> dict[str, Any]:
    return {
        "id": row["id"],
        "session_id": row["session_id"],
        "draft_id": row["draft_id"],
        "revision": row["revision"],
        "identity": row["identity"],
        "turn": json.loads(row["turn"]),
        "committed_at": parse_ts(row["committed_at"]),
    }


def committed_turn_display_from_row(row: Any) -> dict[str, Any]:
    return {
        "session_id": row["session_id"],
        "turn_identity": row["turn_identity"],
        "status": row["status"],
        "narration": row["narration"],
        "display_error": row["display_error"],
        "retryable": bool(row["retryable"]),
        "declaration_message_id": row["declaration_message_id"],
        "reply_message_id": row["reply_message_id"],
    }


def validated_turn_draft(value: Any) -> TurnDraft:
    if isinstance(value, TurnDraft):
        return value.model_copy(deep=True)
    if not isinstance(value, dict):
        raise ValueError("turn draft must be a dictionary")
    return TurnDraft.model_validate(value)


def prepare_turn_commit_identity(
    prepared: dict[str, Any] | None,
    draft_id: str | None,
    revision: int | None,
    identity: str | dict[str, Any] | None,
    commit_identity: str | dict[str, Any] | None,
) -> tuple[str | None, int | None, str | dict[str, Any] | None, dict[str, Any]]:
    data = prepared if isinstance(prepared, dict) else {}
    if draft_id is None:
        draft_id = data.get("draft_id")
    if revision is None:
        revision = data.get("revision")
    if identity is None:
        identity = data.get("identity") or data.get("commit_identity")
    identity = commit_identity if identity is None else identity
    return draft_id, revision, identity, data


def prepare_turn_draft_update(
    current: TurnDraft,
    prompt: str | None,
    plan: dict[str, Any] | None,
    validation: dict[str, Any] | TurnDraftValidation | None,
) -> TurnDraft:
    next_validation = current.validation
    if validation is not None:
        next_validation = (
            validation
            if isinstance(validation, TurnDraftValidation)
            else TurnDraftValidation.model_validate(validation)
        )
    updated_data = current.model_dump(mode="json")
    updated_data.update(
        {
            "prompt": current.prompt if prompt is None else prompt,
            "plan": (
                current.plan.model_dump(mode="json")
                if plan is None
                else (plan.model_dump(mode="json") if hasattr(plan, "model_dump") else plan)
            ),
            "validation": next_validation.model_dump(mode="json"),
            "revision": current.revision + 1,
        }
    )
    return TurnDraft.model_validate(updated_data)


def prepare_character(value: Any) -> tuple[dict[str, Any], str]:
    if not isinstance(value, dict):
        raise ValueError("character result must be a dictionary")
    data = Character.model_validate(value).model_dump(mode="json")
    return data, json.dumps(data)


def prepare_encounter(value: Any) -> tuple[dict[str, Any] | None, str | None]:
    if value is None:
        return None, None
    if not isinstance(value, dict):
        raise ValueError("encounter result must be a dictionary or None")
    data = EncounterState.model_validate(value).model_dump(mode="json")
    return data, json.dumps(data)


def prepare_economy(value: Any) -> dict[str, Any] | None:
    if value is None:
        return None
    if not isinstance(value, dict):
        raise ValueError("economy result must be a dictionary or None")
    if len(json.dumps(value)) > _MAX_PAYLOAD_CHARS:
        raise ValueError("economy result is too large")
    return deepcopy_json(value)


def validate_audit(audit: dict[str, Any] | None, *, required: bool = False) -> None:
    if audit is None:
        if required:
            raise ValueError("mutation audit is required")
        return
    if not isinstance(audit, dict):
        raise ValueError("turn audit must be a dictionary")
    audit_fields = set(_AUDIT_FIELD_LIMITS)
    unknown = set(audit) - audit_fields
    if unknown:
        raise ValueError(f"unknown turn audit fields: {sorted(unknown)}")
    if set(audit) != audit_fields:
        raise ValueError("turn audit fields are incomplete")
    for field, limit in _AUDIT_FIELD_LIMITS.items():
        value = audit[field]
        if not isinstance(value, str) or not value or len(value) > limit:
            raise ValueError(f"invalid bounded turn audit {field}")


def prepare_entity_updates(changes: dict[str, Any], updated_at: str) -> dict[str, Any]:
    values = dict(changes)
    if "aliases" in values:
        values["aliases"] = json.dumps(values["aliases"] or [])
    if "kind" in values:
        values["kind"] = str(values["kind"])
    if "status" in values:
        values["status"] = str(values["status"])
    if "evidence" in values:
        values["evidence"] = None if values["evidence"] is None else json.dumps(values["evidence"])
    values["updated_at"] = updated_at
    return values


def prepare_note_updates(changes: dict[str, Any], updated_at: str) -> dict[str, Any]:
    return {**changes, "updated_at": updated_at}


def merge_message_meta(
    existing_meta_text: str, meta: dict[str, Any] | None
) -> tuple[dict[str, Any], str]:
    merged = {**json.loads(existing_meta_text), **(meta or {})}
    return merged, json.dumps(merged)


@dataclass(frozen=True)
class MessageRevisionSpec:
    content: str | None = None
    canon: bool | None = None
    meta: dict[str, Any] | None = None
    reason: str = ""
    now: str = ""


def prepare_message_revision(
    old_content: str | None,
    old_canon: int | None,
    existing_meta_text: str,
    spec: MessageRevisionSpec | None = None,
    **kwargs: Any,
) -> tuple[str | None, int, str]:
    rev = spec or MessageRevisionSpec(
        content=kwargs.get("content"),
        canon=kwargs.get("canon"),
        meta=kwargs.get("meta"),
        reason=kwargs.get("reason", ""),
        now=kwargs.get("now", ""),
    )
    merged, _ = merge_message_meta(existing_meta_text, rev.meta)
    new_content = old_content
    if rev.content is not None and rev.content != old_content:
        revisions = list(merged.get("revisions", []))
        revisions.append(
            {"content": old_content, "replaced_at": rev.now, "reason": rev.reason}
        )
        merged["revisions"] = revisions
        new_content = rev.content
    meta_text = json.dumps(merged)
    new_canon = old_canon if rev.canon is None else int(rev.canon)
    return new_content, new_canon, meta_text


def build_session_state_update(
    session_id: str,
    turn_draft_text: str,
    *,
    encounter_supplied: bool,
    encounter_text: str | None,
) -> tuple[str, tuple[Any, ...]]:
    if encounter_supplied:
        return (
            "UPDATE sessions SET encounter = ?, turn_draft = ? WHERE id = ?",
            (encounter_text, turn_draft_text, session_id),
        )
    return (
        "UPDATE sessions SET turn_draft = ? WHERE id = ?",
        (turn_draft_text, session_id),
    )


def validate_audit_target(  # noqa: PLR0913
    audit: dict[str, Any],
    *,
    existing_character: dict[str, Any] | None = None,
    existing_encounter: dict[str, Any] | None = None,
    character_supplied: bool = False,
    character_data: dict[str, Any] | None = None,
    encounter_supplied: bool = False,
    encounter_data: dict[str, Any] | None = None,
    economy_supplied: bool = False,
    economy_data: dict[str, Any] | None = None,
) -> None:
    target_type = audit["target_type"]
    target_id = audit["target_id"]
    if target_type in ("character", "encounter"):
        if target_type == "character":
            existing, supplied, data = existing_character, character_supplied, character_data
        else:
            existing, supplied, data = existing_encounter, encounter_supplied, encounter_data
        owned_id = (
            data["id"]
            if supplied and data is not None
            else (existing.get("id") if existing is not None else None)
        )
    elif target_type == "economy":
        if economy_supplied is False or economy_data is None:
            raise ValueError("economy target does not belong to this session")
        owned_id = target_id
    else:
        raise ValueError("unsupported turn audit target type")
    if owned_id is None or target_id != owned_id:
        raise ValueError("character target does not belong to this session")


def build_update(values: dict[str, Any], table: str, where_column: str) -> tuple[str, list[Any]]:
    assignments = ", ".join(f"{column} = ?" for column in values)
    return f"UPDATE {table} SET {assignments} WHERE {where_column} = ?", [*values.values()]


def build_entity_list_query(
    session_id: str | None,
    status: str | None,
    kind: str | None,
) -> tuple[str, list[Any]]:
    clauses: list[str] = []
    params: list[Any] = []
    if session_id is not None:
        clauses.append(
            "(world_entities.session_id IS NULL OR world_entities.session_id = ? "
            "OR EXISTS (SELECT 1 FROM session_campaign_entities "
            "WHERE session_campaign_entities.session_id = ? "
            "AND session_campaign_entities.entity_id = world_entities.id))"
        )
        params.extend((session_id, session_id))
    if status is not None:
        clauses.append("status = ?")
        params.append(status)
    if kind is not None:
        clauses.append("kind = ?")
        params.append(kind)
    where = f" WHERE {' AND '.join(clauses)}" if clauses else ""
    return f"SELECT * FROM world_entities{where} ORDER BY updated_at DESC, id ASC", params


def _resolve_final_intent_content(
    final_intent: dict[str, Any] | None,
    prepared: dict[str, Any],
) -> str:
    if final_intent is None:
        content = str(prepared.get("prompt") or "") or str(prepared.get("narration") or "") or "Committed turn declaration"
    else:
        if not isinstance(final_intent, dict):
            raise ValueError("final intent must be a dictionary")
        content = final_intent.get("content")
    if not isinstance(content, str) or not content or len(content) > _MAX_PAYLOAD_CHARS:
        raise ValueError("invalid committed turn final intent")
    return content


def _resolve_receipt_payload(
    receipt: dict[str, Any] | None,
    identity_text: str,
    prepared: dict[str, Any],
) -> tuple[str, dict[str, Any]]:
    if receipt is None:
        evidence: Any = {"outcomes": prepared.get("outcomes"), "tool_results": prepared.get("tool_results")}
        receipt_identity: Any = f"receipt:{identity_text}"
    else:
        if not isinstance(receipt, dict):
            raise ValueError("receipt must be a dictionary")
        receipt_identity = receipt.get("identity")
        evidence = receipt.get("evidence")
    if not isinstance(receipt_identity, str) or not receipt_identity or len(receipt_identity) > _MAX_RECEIPT_ID_CHARS:
        raise ValueError("invalid committed turn receipt identity")
    if not isinstance(evidence, dict):
        raise ValueError("committed turn receipt evidence must be a dictionary")
    return receipt_identity, evidence


def _extract_committed_effects(prepared: dict[str, Any]) -> list[dict[str, Any]]:
    committed_effects: list[dict[str, Any]] = []
    for item in (prepared.get("tool_results") or []) + (prepared.get("outcomes") or []):
        if not isinstance(item, dict):
            continue
        result = item.get("result")
        if not isinstance(result, dict):
            continue
        meta = result.get("meta")
        if isinstance(meta, dict) and isinstance(meta.get("committed_effect"), dict):
            effect = deepcopy_json(meta["committed_effect"])
            if effect not in committed_effects:
                committed_effects.append(effect)
    return committed_effects


def _serialize_audit(audit: dict[str, Any] | None) -> dict[str, Any] | None:
    if not isinstance(audit, dict):
        return None
    timestamp = audit.get("timestamp")
    return deepcopy_json({**audit, "timestamp": timestamp.isoformat() if isinstance(timestamp, datetime) else timestamp})


def _build_turn_resolution(
    prepared: dict[str, Any],
    identity_text: str,
    receipt_id: str,
    receipt_identity: str,
    resolution_ctx: dict[str, Any],
) -> dict[str, Any]:
    resolution_plan = prepared.get("plan") or resolution_ctx["plan"]
    return {
        "turn_id": resolution_ctx["turn_id"],
        "draft_id": resolution_ctx["draft_id"],
        "revision": resolution_ctx["revision"],
        "turn_identity": identity_text,
        "receipt_id": receipt_id,
        "receipt_identity": receipt_identity,
        "prompt": prepared.get("prompt") or resolution_ctx["prompt"],
        "plan": deepcopy_json(resolution_plan),
        "normalized_plan": deepcopy_json(resolution_plan),
        "outcomes": deepcopy_json(prepared.get("outcomes") or []),
        "tool_results": deepcopy_json(prepared.get("tool_results") or []),
        "committed_effects": deepcopy_json(_extract_committed_effects(prepared)),
        "character": deepcopy_json(resolution_ctx["character"]),
        "encounter": deepcopy_json(resolution_ctx["encounter"]),
        "economy": deepcopy_json(resolution_ctx["economy"]),
        "audit": _serialize_audit(resolution_ctx["audit"]),
    }


def prepare_commit_message_bundle(  # noqa: PLR0913
    session_id: str,
    identity_text: str,
    final_intent: dict[str, Any] | None,
    receipt: dict[str, Any] | None,
    prepared: dict[str, Any],
    *,
    turn_id: str,
    draft_id: str,
    revision: int,
    prompt: str,
    plan: dict[str, Any],
    character: dict[str, Any] | None,
    encounter: dict[str, Any] | None,
    economy: dict[str, Any] | None,
    audit: dict[str, Any] | None,
) -> dict[str, Any]:
    digest = hashlib.sha256(f"{session_id}:{identity_text}".encode()).hexdigest()[:_DIGEST_HEX_LEN]
    final_id = f"turn-final-{digest}"
    receipt_id = f"turn-receipt-{digest}"

    content = _resolve_final_intent_content(final_intent, prepared)
    receipt_identity, base_evidence = _resolve_receipt_payload(receipt, identity_text, prepared)

    evidence = deepcopy_json(base_evidence)
    res_ctx = {"turn_id": turn_id, "draft_id": draft_id, "revision": revision, "prompt": prompt, "plan": plan, "character": character, "encounter": encounter, "economy": economy, "audit": audit}
    evidence["resolution"] = _build_turn_resolution(prepared, identity_text, receipt_id, receipt_identity, res_ctx)
    if len(json.dumps(evidence)) > _MAX_PAYLOAD_CHARS:
        raise ValueError("committed turn receipt evidence is too large")

    receipt_content = (
        receipt.get("content")
        if isinstance(receipt, dict) and isinstance(receipt.get("content"), str)
        else f"Committed turn {identity_text}: mechanical receipt"
    )
    if len(receipt_content) > _MAX_PAYLOAD_CHARS:
        raise ValueError("committed turn receipt content is too large")

    return {
        "final_id": final_id,
        "receipt_id": receipt_id,
        "content": content,
        "receipt_content": receipt_content,
        "receipt_identity": receipt_identity,
        "evidence": evidence,
        "final_meta": {"kind": "narrative", "turn_identity": identity_text, "final_intent": True},
        "receipt_meta": {"kind": "admin", "turn_identity": identity_text, "receipt": True, "receipt_identity": receipt_identity, "evidence": deepcopy_json(evidence)},
    }


def sqlite_path(database_url: str) -> str:
    prefix = "sqlite:///"
    path = database_url[len(prefix) :] if database_url.startswith(prefix) else ""
    if not path:
        raise ValueError(
            "Unsupported database url; only sqlite:///<path> and sqlite:///:memory: are supported"
        )
    return path


def validate_committed_turn_display(
    status: str,
    narration: str | None,
    display_error: str | None,
) -> None:
    if status not in {"success", "display_failed"}:
        raise ValueError("invalid committed turn display status")
    if narration is not None and (not isinstance(narration, str) or len(narration) > _MAX_PAYLOAD_CHARS):
        raise ValueError("invalid committed turn narration")
    if display_error is not None and (not isinstance(display_error, str) or len(display_error) > _MAX_DISPLAY_ERROR_CHARS):
        raise ValueError("invalid committed turn display error")
