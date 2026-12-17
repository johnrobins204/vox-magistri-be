"""Repository for turn drafts, atomic turn commits, and committed turn display state."""

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.constants import LIMITS
from app.repos.characters import SqliteCharacterRepo
from app.repos.db import SqliteDatabase
from app.repos.repo_helpers import (
    audit_from_row,
    build_session_state_update,
    committed_turn_display_from_row,
    committed_turn_from_row,
    deepcopy_json,
    prepare_character,
    prepare_commit_message_bundle,
    prepare_economy,
    prepare_encounter,
    prepare_turn_commit_identity,
    prepare_turn_draft_update,
    validate_audit,
    validate_audit_target,
    validate_committed_turn_display,
    validated_turn_draft,
)
from app.schemas.turn import TurnDraft, TurnDraftValidation

MUTATION_UNSET: object = object()
_TERMINAL_LIFECYCLES = frozenset({"canceled", "committed"})
_SUPPORTED_TURN_AUDIT_TARGETS = frozenset({"character", "encounter", "economy"})
_MAX_TURN_PAYLOAD_BYTES = 65536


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
    if not isinstance(session_id, str) or not session_id or len(session_id) > LIMITS.session_id_max_len:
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
    *,
    draft_id: str | None,
    revision: int | None,
    identity: str | dict[str, Any] | None,
    commit_identity: str | dict[str, Any] | None,
    turn: dict[str, Any] | None,
    prepared_turn: dict[str, Any] | None,
    immutable_turn: dict[str, Any] | None,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    economy: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
    final_intent: dict[str, Any] | None,
    receipt: dict[str, Any] | None,
) -> _PreparedTurnCommit:
    raw_prepared = (
        immutable_turn
        if immutable_turn is not None
        else prepared_turn if prepared_turn is not None else turn
    )
    resolved_draft_id, resolved_revision, resolved_identity, prepared = (
        prepare_turn_commit_identity(raw_prepared, draft_id, revision, identity, commit_identity)
    )
    _validate_turn_header(session_id, resolved_draft_id, resolved_revision, prepared)
    identity_text, turn_text = _serialize_turn_identity_and_body(resolved_identity, prepared)

    economy_supplied = economy is not MUTATION_UNSET
    economy_data = prepare_economy(economy) if economy_supplied else None
    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )

    audit_id: str | None = None
    if audit is not None:
        validate_audit(audit)
        if audit["target_type"] not in _SUPPORTED_TURN_AUDIT_TARGETS:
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
        audit=audit,
        audit_id=audit_id,
        final_intent=final_intent,
        receipt=receipt,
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


class SqliteTurnRepo:
    """SQLite-backed repository for turn drafts, commits, and display records."""

    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db
        self._characters = SqliteCharacterRepo(db)

    def get_turn_draft(
        self,
        session_id: str,
        draft_id: str | None = None,
    ) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT turn_draft FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["turn_draft"] is None:
                return None
            draft = validated_turn_draft(json.loads(row["turn_draft"]))
            if draft_id is not None and draft.draft_id != draft_id:
                raise KeyError(draft_id)
            return draft.model_dump(mode="json")

    def start_turn_draft(
        self,
        session_id: str,
        draft: dict[str, Any] | TurnDraft | None = None,
        *,
        prompt: str = "",
        plan: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        draft_value = _build_new_turn_draft(session_id, draft, prompt=prompt, plan=plan)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT turn_draft FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["turn_draft"] is not None:
                current = validated_turn_draft(json.loads(row["turn_draft"]))
                if current.lifecycle == "active":
                    return current.model_dump(mode="json")
            text = json.dumps(draft_value.model_dump(mode="json"))
            cursor = conn.execute(
                "UPDATE sessions SET turn_draft = ? WHERE id = ?", (text, session_id)
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return draft_value.model_dump(mode="json")

    def update_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        prompt: str | None = None,
        plan: dict[str, Any] | None = None,
        validation: dict[str, Any] | TurnDraftValidation | None = None,
    ) -> dict[str, Any]:
        if not isinstance(revision, int) or revision < 1:
            raise ValueError("invalid turn draft revision")
        with self._db.transaction() as conn:
            current = _load_active_draft(conn, session_id, draft_id, revision)
            updated = prepare_turn_draft_update(current, prompt, plan, validation)
            text = json.dumps(updated.model_dump(mode="json"))
            conn.execute("UPDATE sessions SET turn_draft = ? WHERE id = ?", (text, session_id))
        return updated.model_dump(mode="json")

    def _terminalize_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        lifecycle: str,
    ) -> dict[str, Any]:
        if lifecycle not in _TERMINAL_LIFECYCLES:
            raise ValueError("invalid turn draft lifecycle")
        with self._db.transaction() as conn:
            current = _load_active_draft(conn, session_id, draft_id, revision)
            terminal = current.model_copy(update={"lifecycle": lifecycle}, deep=True)
            text = json.dumps(terminal.model_dump(mode="json"))
            conn.execute("UPDATE sessions SET turn_draft = ? WHERE id = ?", (text, session_id))
        return terminal.model_dump(mode="json")

    def cancel_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> dict[str, Any]:
        return self._terminalize_turn_draft(session_id, draft_id, revision, "canceled")

    def get_committed_turn(
        self,
        session_id: str,
        turn_identity: str,
    ) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM committed_turns WHERE session_id = ? "
                "AND (id = ? OR draft_id = ? OR identity = ?)",
                (session_id, turn_identity, turn_identity, turn_identity),
            ).fetchone()
            if row is None:
                return None
            return _attach_turn_receipt(conn, session_id, committed_turn_from_row(row))

    def list_committed_turns(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM committed_turns WHERE session_id = ? "
                "ORDER BY committed_at DESC, id ASC",
                (session_id,),
            ).fetchall()
            return [committed_turn_from_row(row) for row in rows]

    def save_committed_turn_display(
        self,
        session_id: str,
        turn_identity: str,
        *,
        status: str,
        narration: str | None = None,
        display_error: str | None = None,
        retryable: bool = False,
        declaration_message_id: str | None = None,
        reply_message_id: str | None = None,
    ) -> dict[str, Any]:
        validate_committed_turn_display(status, narration, display_error)
        timestamp = datetime.now(UTC).isoformat()
        with self._db.transaction() as conn:
            owned = conn.execute(
                "SELECT 1 FROM committed_turns WHERE session_id = ? AND identity = ?",
                (session_id, turn_identity),
            ).fetchone()
            if owned is None:
                raise KeyError(turn_identity)
            conn.execute(
                "INSERT INTO committed_turn_display "
                "(session_id, turn_identity, status, narration, display_error, "
                "retryable, declaration_message_id, reply_message_id, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) "
                "ON CONFLICT(session_id, turn_identity) DO UPDATE SET "
                "status = excluded.status, narration = excluded.narration, "
                "display_error = excluded.display_error, retryable = excluded.retryable, "
                "declaration_message_id = excluded.declaration_message_id, "
                "reply_message_id = excluded.reply_message_id, updated_at = excluded.updated_at",
                (
                    session_id,
                    turn_identity,
                    status,
                    narration,
                    display_error,
                    int(retryable),
                    declaration_message_id,
                    reply_message_id,
                    timestamp,
                ),
            )
        return {
            "session_id": session_id,
            "turn_identity": turn_identity,
            "status": status,
            "narration": narration,
            "display_error": display_error,
            "retryable": retryable,
            "declaration_message_id": declaration_message_id,
            "reply_message_id": reply_message_id,
        }

    def get_committed_turn_display(
        self, session_id: str, turn_identity: str
    ) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM committed_turn_display WHERE session_id = ? AND turn_identity = ?",
                (session_id, turn_identity),
            ).fetchone()
            return None if row is None else committed_turn_display_from_row(row)

    def _insert_commit_messages(
        self,
        conn: sqlite3.Connection,
        session_id: str,
        req: _PreparedTurnCommit,
        *,
        draft: TurnDraft,
        existing_character: dict[str, Any] | None,
        existing_encounter: dict[str, Any] | None,
        audit: dict[str, Any] | None,
    ) -> dict[str, Any]:
        character = (
            req.character_data
            if req.character_supplied
            else (existing_character if isinstance(existing_character, dict) else None)
        )
        encounter = (
            req.encounter_data
            if req.encounter_supplied
            else (existing_encounter if isinstance(existing_encounter, dict) else None)
        )
        bundle = prepare_commit_message_bundle(
            session_id,
            req.identity_text,
            req.final_intent,
            req.receipt,
            req.prepared,
            turn_id=req.turn_id,
            draft_id=req.draft_id,
            revision=req.revision,
            prompt=draft.prompt,
            plan=draft.plan.model_dump(mode="json"),
            character=character,
            encounter=encounter,
            economy=req.economy_data if req.economy_supplied else None,
            audit=audit,
        )
        final_id = bundle["final_id"]
        receipt_id = bundle["receipt_id"]
        timestamp = datetime.now(UTC).isoformat()
        conn.execute(
            "INSERT OR IGNORE INTO messages "
            "(session_id, id, client_message_id, role, content, status, meta, created_at, updated_at) "
            "VALUES (?, ?, NULL, 'user', ?, 'completed', ?, ?, ?)",
            (
                session_id,
                final_id,
                bundle["content"],
                json.dumps(bundle["final_meta"]),
                timestamp,
                timestamp,
            ),
        )
        conn.execute(
            "INSERT OR IGNORE INTO messages "
            "(session_id, id, client_message_id, role, content, status, meta, created_at, updated_at) "
            "VALUES (?, ?, NULL, 'assistant', ?, 'completed', ?, ?, ?)",
            (
                session_id,
                receipt_id,
                bundle["receipt_content"],
                json.dumps(bundle["receipt_meta"]),
                timestamp,
                timestamp,
            ),
        )
        return {
            "final_intent_id": final_id,
            "receipt_id": receipt_id,
            "evidence": bundle["evidence"],
        }

    def _find_replayed_turn(
        self,
        conn: sqlite3.Connection,
        session_id: str,
        req: _PreparedTurnCommit,
    ) -> dict[str, Any] | None:
        replay = conn.execute(
            "SELECT * FROM committed_turns WHERE session_id = ? AND identity = ?",
            (session_id, req.identity_text),
        ).fetchone()
        if replay is None:
            return None
        replayed = committed_turn_from_row(replay)
        if replayed["draft_id"] != req.draft_id or replayed["revision"] != req.revision:
            raise ValueError("commit identity belongs to a different draft")
        return _attach_turn_receipt(conn, session_id, replayed)

    def _persist_turn_audit(
        self,
        conn: sqlite3.Connection,
        session_id: str,
        req: _PreparedTurnCommit,
        existing_character: dict[str, Any] | None,
        existing_encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        audit = req.audit
        if audit is None:
            return None
        validate_audit_target(
            audit,
            existing_character=existing_character,
            existing_encounter=existing_encounter,
            character_supplied=req.character_supplied,
            character_data=req.character_data,
            encounter_supplied=req.encounter_supplied,
            encounter_data=req.encounter_data,
            economy_supplied=req.economy_supplied,
            economy_data=req.economy_data,
        )
        conn.execute(
            "INSERT INTO mutation_audit "
            "(id, timestamp, source, command, session_id, target_type, "
            "target_id, outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                req.audit_id,
                req.timestamp.isoformat(),
                audit["source"],
                audit["command"],
                session_id,
                audit["target_type"],
                audit["target_id"],
                audit["outcome"],
                audit["reason"],
            ),
        )
        audit_row = conn.execute(
            "SELECT * FROM mutation_audit WHERE id = ?", (req.audit_id,)
        ).fetchone()
        return None if audit_row is None else audit_from_row(audit_row)

    def _persist_turn_commit(
        self,
        conn: sqlite3.Connection,
        session_id: str,
        req: _PreparedTurnCommit,
        draft: TurnDraft,
        existing_character: dict[str, Any] | None,
        existing_encounter: dict[str, Any] | None,
    ) -> dict[str, Any]:
        turn_draft_text = json.dumps(
            draft.model_copy(update={"lifecycle": "committed"}, deep=True).model_dump(mode="json")
        )
        state_query, state_params = build_session_state_update(
            session_id,
            turn_draft_text,
            encounter_supplied=req.encounter_supplied,
            encounter_text=req.encounter_text,
        )
        cursor = conn.execute(state_query, state_params)
        if cursor.rowcount == 0:
            raise KeyError(session_id)
        if req.character_supplied:
            self._characters.update_session_character(
                conn,
                session_id,
                req.character_data,
                req.character_text,
                req.timestamp.isoformat(),
            )

        conn.execute(
            "INSERT INTO committed_turns "
            "(id, session_id, draft_id, revision, identity, turn, committed_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                req.turn_id,
                session_id,
                req.draft_id,
                req.revision,
                req.identity_text,
                req.turn_text,
                req.timestamp.isoformat(),
            ),
        )
        persisted_audit = self._persist_turn_audit(
            conn, session_id, req, existing_character, existing_encounter
        )
        return self._insert_commit_messages(
            conn,
            session_id,
            req,
            draft=draft,
            existing_character=existing_character,
            existing_encounter=existing_encounter,
            audit=persisted_audit,
        )

    def commit_turn(
        self,
        session_id: str,
        *,
        draft_id: str | None = None,
        revision: int | None = None,
        identity: str | dict[str, Any] | None = None,
        commit_identity: str | dict[str, Any] | None = None,
        turn: dict[str, Any] | None = None,
        prepared_turn: dict[str, Any] | None = None,
        immutable_turn: dict[str, Any] | None = None,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        economy: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
        final_intent: dict[str, Any] | None = None,
        receipt: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_turn_commit(
            session_id,
            draft_id=draft_id,
            revision=revision,
            identity=identity,
            commit_identity=commit_identity,
            turn=turn,
            prepared_turn=prepared_turn,
            immutable_turn=immutable_turn,
            character=character,
            encounter=encounter,
            economy=economy,
            audit=audit,
            final_intent=final_intent,
            receipt=receipt,
        )
        with self._db.transaction() as conn:
            replayed = self._find_replayed_turn(conn, session_id, req)
            if replayed is not None:
                return replayed
            row = conn.execute(
                "SELECT encounter, turn_draft FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            draft = _validate_commit_draft(row["turn_draft"], req.draft_id, req.revision)
            existing_character = self._characters.get_session_character(conn, session_id)
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_commit_targets(req, existing_character, existing_encounter)
            message_ids = self._persist_turn_commit(
                conn, session_id, req, draft, existing_character, existing_encounter
            )
        return _format_turn_commit_response(session_id, req, message_ids)
