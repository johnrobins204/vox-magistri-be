"""Repository for session lifecycle, state snapshots, and audited mutations."""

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
    deepcopy_json,
    message_from_row,
    prepare_character,
    prepare_encounter,
    validate_audit,
    validate_audit_target,
)

MUTATION_UNSET: object = object()


@dataclass(frozen=True)
class _PreparedMutation:
    audit_id: str
    timestamp: datetime
    audit: dict[str, Any]
    character_supplied: bool
    character_data: dict[str, Any] | None
    character_text: str | None
    encounter_supplied: bool
    encounter_data: dict[str, Any] | None
    encounter_text: str | None


def _prepare_mutation(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > LIMITS.session_id_max_len:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def _validate_mutation_targets(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def _apply_session_target_updates(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def _insert_campaign_entities(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


class SqliteSessionRepo:
    """SQLite-backed repository for sessions, campaign setup, state, and audits."""

    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db
        self._characters = SqliteCharacterRepo(db)

    def get_session(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def create_session(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_data, character_text = (
            (None, None) if character is None else prepare_character(character)
        )
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            timestamp = datetime.now(UTC).isoformat()
            conn.execute(
                "INSERT INTO sessions (id, created_at, campaign_prompt) VALUES (?, ?, ?)",
                (session_id, timestamp, prompt),
            )
            if character_data is not None and character_text is not None:
                self._characters.create_session_character(
                    conn,
                    session_id,
                    character_data,
                    character_text,
                    timestamp,
                )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def get_campaign_setup(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def get_encounter(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def save_encounter(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def get_character(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            return self._characters.get_session_character(conn, session_id)

    def commit_mutation(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = self._characters.get_session_character(conn, session_id)
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            if req.character_supplied:
                self._characters.update_session_character(
                    conn,
                    session_id,
                    req.character_data,
                    req.character_text,
                    req.timestamp.isoformat(),
                )
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def save_mutation_result(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def list_mutation_audit(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= LIMITS.query_max_limit:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]
