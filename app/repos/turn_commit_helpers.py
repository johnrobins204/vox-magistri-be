"""Pure preparation, validation, and formatting helpers for SqliteTurnRepo."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.constants import LIMITS
from app.repos.repo_helpers import (
    deepcopy_json,
    prepare_character,
    prepare_economy,
    prepare_encounter,
    prepare_turn_commit_identity,
    validate_audit,
    validated_turn_draft,
)
from app.schemas.turn import TurnDraft

_MAX_TURN_PAYLOAD_BYTES = 65536


_SUPPORTED_TURN_AUDIT_TARGETS = frozenset({"character", "encounter", "economy"})


MUTATION_UNSET = object()


@dataclass(frozen=True)
class TurnCommitRequest:
    draft_id: str | None = None
    revision: int | None = None
    identity: str | dict[str, Any] | None = None
    commit_identity: str | dict[str, Any] | None = None
    turn: dict[str, Any] | None = None
    prepared_turn: dict[str, Any] | None = None
    immutable_turn: dict[str, Any] | None = None
    character: dict[str, Any] | None | object = MUTATION_UNSET
    encounter: dict[str, Any] | None | object = MUTATION_UNSET
    economy: dict[str, Any] | None | object = MUTATION_UNSET
    audit: dict[str, Any] | None = None
    final_intent: dict[str, Any] | None = None
    receipt: dict[str, Any] | None = None

    @classmethod
    def from_payload(
        cls,
        request: TurnCommitRequest | None = None,
        kwargs: dict[str, Any] | None = None,
    ) -> TurnCommitRequest:
        if request is not None and not kwargs:
            return request
        merged: dict[str, Any] = {}
        if request is not None:
            for field_name in cls.__dataclass_fields__:
                merged[field_name] = getattr(request, field_name)
        if kwargs:
            merged.update(kwargs)
        return cls(**merged)

@dataclass(frozen=True)
class CommittedTurnDisplaySpec:
    status: str
    narration: str | None = None
    display_error: str | None = None
    retryable: bool = False
    declaration_message_id: str | None = None
    reply_message_id: str | None = None

    @classmethod
    def from_payload(
        cls,
        display: CommittedTurnDisplaySpec | None = None,
        kwargs: dict[str, Any] | None = None,
    ) -> CommittedTurnDisplaySpec:
        if display is not None and not kwargs:
            return display
        merged: dict[str, Any] = {}
        if display is not None:
            merged = {
                "status": display.status,
                "narration": display.narration,
                "display_error": display.display_error,
                "retryable": display.retryable,
                "declaration_message_id": display.declaration_message_id,
                "reply_message_id": display.reply_message_id,
            }
        if kwargs:
            merged.update(kwargs)
        return cls(**merged)


@dataclass(frozen=True)
class _PreparedTurnCommit:
    turn_id: str
    draft_id: str
    revision: int
    identity_text: str
    prepared: dict[str, Any]
    turn_text: str
    timestamp: datetime
    character_supplied: bool
    character_data: dict[str, Any] | None
    character_text: str | None
    encounter_supplied: bool
    encounter_data: dict[str, Any] | None
    encounter_text: str | None
    economy_supplied: bool
    economy_data: dict[str, Any] | None
    audit: dict[str, Any] | None
    audit_id: str | None
    final_intent: dict[str, Any] | None
    receipt: dict[str, Any] | None


def _build_new_turn_draft(
    session_id: str,
    draft: dict[str, Any] | TurnDraft | None,
    *,
    prompt: str,
    plan: dict[str, Any] | None,
) -> TurnDraft:
    if draft is None:
        draft_value = TurnDraft(
            draft_id=str(uuid4()),
            session_id=session_id,
            revision=1,
            lifecycle="active",
            prompt=prompt,
            plan=plan if plan is not None else {},
        )
    else:
        draft_value = validated_turn_draft(draft)
    if draft_value.session_id != session_id:
        raise KeyError(draft_value.draft_id)
    if draft_value.lifecycle != "active":
        raise ValueError("new turn draft must be active")
    return draft_value


def _load_active_draft(
    conn: sqlite3.Connection,
    session_id: str,
    draft_id: str,
    revision: int,
) -> TurnDraft:
    row = conn.execute("SELECT turn_draft FROM sessions WHERE id = ?", (session_id,)).fetchone()
    if row is None:
        raise KeyError(session_id)
    if row["turn_draft"] is None:
        raise KeyError(draft_id)
    current = validated_turn_draft(json.loads(row["turn_draft"]))
    if current.draft_id != draft_id:
        raise KeyError(draft_id)
    if current.lifecycle != "active":
        raise ValueError("draft is not active")
    if current.revision != revision:
        raise ValueError("stale turn draft revision")
    return current


def _validate_commit_draft(
    raw_draft: str | None,
    draft_id: str,
    revision: int,
) -> TurnDraft:
    if raw_draft is None:
        raise KeyError(draft_id)
    draft = validated_turn_draft(json.loads(raw_draft))
    if draft.draft_id != draft_id:
        raise ValueError("draft does not belong to this session")
    if draft.revision != revision:
        raise ValueError("stale turn draft revision")
    if draft.lifecycle != "active":
        raise ValueError("draft is not active")
    if not draft.validation.valid:
        raise ValueError("draft validation failed")
    return draft


def _validate_turn_header(
    session_id: str,
    draft_id: Any,
    revision: Any,
    prepared: Any,
) -> None:
    if (
        not isinstance(session_id, str)
        or not session_id
        or len(session_id) > LIMITS.session_id_max_len
    ):
        raise ValueError("invalid turn session id")
    if not isinstance(draft_id, str) or not draft_id or len(draft_id) > LIMITS.draft_id_max_len:
        raise ValueError("invalid turn draft id")
    if not isinstance(revision, int) or revision < 1:
        raise ValueError("invalid turn draft revision")
    if not isinstance(prepared, dict):
        raise ValueError("prepared immutable turn must be a dictionary")


def _serialize_turn_identity_and_body(
    identity: Any,
    prepared: dict[str, Any],
) -> tuple[str, str]:
    if isinstance(identity, dict):
        identity_text = json.dumps(identity, sort_keys=True, separators=(",", ":"))
    else:
        if not isinstance(identity, str) or not identity or len(identity) > LIMITS.identity_max_len:
            raise ValueError("invalid turn commit identity")
        identity_text = identity
    turn_text = json.dumps(prepared)
    if len(turn_text) > _MAX_TURN_PAYLOAD_BYTES:
        raise ValueError("prepared turn is too large")
    return identity_text, turn_text


def _prepare_turn_commit(
    session_id: str,
    request: TurnCommitRequest,
) -> _PreparedTurnCommit:
    raw_prepared = (
        request.immutable_turn
        if request.immutable_turn is not None
        else request.prepared_turn if request.prepared_turn is not None else request.turn
    )
    resolved_draft_id, resolved_revision, resolved_identity, prepared = (
        prepare_turn_commit_identity(
            raw_prepared,
            request.draft_id,
            request.revision,
            request.identity,
            request.commit_identity,
        )
    )
    _validate_turn_header(session_id, resolved_draft_id, resolved_revision, prepared)
    identity_text, turn_text = _serialize_turn_identity_and_body(resolved_identity, prepared)

    economy_supplied = request.economy is not MUTATION_UNSET
    economy_data = prepare_economy(request.economy) if economy_supplied else None
    character_supplied = request.character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(request.character) if character_supplied else (None, None)
    )
    encounter_supplied = request.encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(request.encounter) if encounter_supplied else (None, None)
    )

    audit_id: str | None = None
    if request.audit is not None:
        validate_audit(request.audit)
        if request.audit["target_type"] not in _SUPPORTED_TURN_AUDIT_TARGETS:
            raise ValueError("unsupported turn audit target type")
        audit_id = str(uuid4())

    return _PreparedTurnCommit(
        turn_id=str(uuid4()),
        draft_id=resolved_draft_id,
        revision=resolved_revision,
        identity_text=identity_text,
        prepared=prepared,
        turn_text=turn_text,
        timestamp=datetime.now(UTC),
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
        economy_supplied=economy_supplied,
        economy_data=economy_data,
        audit=request.audit,
        audit_id=audit_id,
        final_intent=request.final_intent,
        receipt=request.receipt,
    )


def _validate_commit_targets(
    req: _PreparedTurnCommit,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        if req.character_data["id"] != existing_character["id"]:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and None not in (req.encounter_data, existing_encounter)
        and req.encounter_data["id"] != existing_encounter["id"]
    ):
        raise ValueError("encounter target does not belong to this session")
    if (
        req.economy_supplied
        and req.economy_data is not None
        and not isinstance(req.economy_data, dict)
    ):
        raise ValueError("economy result must be a dictionary")


def _attach_turn_receipt(
    conn: sqlite3.Connection,
    session_id: str,
    replayed: dict[str, Any],
) -> dict[str, Any]:
    turn_identity = replayed["identity"]
    digest = hashlib.sha256(f"{session_id}:{turn_identity}".encode()).hexdigest()[:24]
    receipt_id = f"turn-receipt-{digest}"
    final_intent_id = f"turn-final-{digest}"
    receipt_row = conn.execute(
        "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
        (session_id, receipt_id),
    ).fetchone()
    replay_receipt_identity = f"receipt:{turn_identity}"
    replay_evidence: dict[str, Any] | None = None
    if receipt_row is not None:
        receipt_meta = json.loads(receipt_row["meta"])
        replay_receipt_identity = receipt_meta.get("receipt_identity", replay_receipt_identity)
        evidence = receipt_meta.get("evidence")
        if isinstance(evidence, dict):
            replay_evidence = deepcopy_json(evidence)
    replayed["receipt"] = {
        "identity": replay_receipt_identity,
        "turn_identity": turn_identity,
        "message_id": receipt_id,
        "final_intent_message_id": final_intent_id,
    }
    if replay_evidence is not None:
        replayed["receipt"]["evidence"] = replay_evidence
    return replayed


def _format_turn_commit_response(
    session_id: str,
    req: _PreparedTurnCommit,
    message_ids: dict[str, Any] | None,
) -> dict[str, Any]:
    receipt_identity = (
        req.receipt["identity"]
        if isinstance(req.receipt, dict) and isinstance(req.receipt.get("identity"), str)
        else f"receipt:{req.identity_text}"
    )
    return {
        "id": req.turn_id,
        "session_id": session_id,
        "draft_id": req.draft_id,
        "revision": req.revision,
        "identity": req.identity_text,
        "turn": deepcopy_json(req.prepared),
        "economy": deepcopy_json(req.economy_data) if req.economy_supplied else None,
        "committed_at": req.timestamp,
        "receipt": {
            "identity": receipt_identity,
            "turn_identity": req.identity_text,
            "message_id": message_ids["receipt_id"] if message_ids is not None else None,
            "final_intent_message_id": (
                message_ids["final_intent_id"] if message_ids is not None else None
            ),
            "evidence": (
                deepcopy_json(message_ids["evidence"]) if message_ids is not None else None
            ),
        },
    }
