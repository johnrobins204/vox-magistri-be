"""Repository for world entities and campaign notes."""

import json
import sqlite3
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.repos.db import SqliteDatabase
from app.repos.repo_helpers import (
    build_entity_list_query,
    build_update,
    entity_from_row,
    note_from_row,
    prepare_entity_updates,
    prepare_note_updates,
)

_ENTITY_EDITABLE = frozenset({"name", "kind", "aliases", "notes", "status", "evidence"})
_NOTE_EDITABLE = frozenset({"title", "content"})


def _validate_editable_fields(
    changes: dict[str, Any],
    allowed: frozenset[str],
    label: str,
) -> None:
    unknown = set(changes) - allowed
    if unknown:
        raise ValueError(f"{label} fields not editable: {sorted(unknown)}")


from app.type_defs import EntityCreateSpec


class SqliteWorldRepo:
    """SQLite-backed repository for world entities and campaign notes."""

    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db

    def _apply_row_update(self, table: str, record_id: str, values: dict[str, Any]) -> sqlite3.Row:
        query, params = build_update(values, table, "id")
        with self._db.transaction() as conn:
            cursor = conn.execute(query, [*params, record_id])
            if cursor.rowcount == 0:
                raise KeyError(record_id)
            return conn.execute(f"SELECT * FROM {table} WHERE id = ?", (record_id,)).fetchone()

    def create_entity(
        self,
        *,
        name: str,
        spec: EntityCreateSpec | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        ent = spec or EntityCreateSpec(
            kind=kwargs.get("kind", "other"),
            aliases=kwargs.get("aliases"),
            notes=kwargs.get("notes", ""),
            status=kwargs.get("status", "canon"),
            session_id=kwargs.get("session_id"),
            evidence=kwargs.get("evidence"),
        )
        entity_id = str(uuid4())
        aliases_text = json.dumps(ent.aliases or [])
        evidence_text = None if ent.evidence is None else json.dumps(ent.evidence)
        now = datetime.now(UTC)
        now_text = now.isoformat()
        with self._db.transaction() as conn:
            if ent.session_id is not None:
                self._db.require_session(ent.session_id)
            conn.execute(
                "INSERT INTO world_entities (id, session_id, kind, name, aliases, notes, "
                "status, evidence, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    entity_id,
                    ent.session_id,
                    str(ent.kind),
                    name,
                    aliases_text,
                    ent.notes,
                    str(ent.status),
                    evidence_text,
                    now_text,
                    now_text,
                ),
            )
        return {
            "id": entity_id,
            "session_id": ent.session_id,
            "kind": str(ent.kind),
            "name": name,
            "aliases": json.loads(aliases_text),
            "notes": ent.notes,
            "status": str(ent.status),
            "evidence": None if evidence_text is None else json.loads(evidence_text),
            "created_at": now,
            "updated_at": now,
        }

    def get_entity(self, entity_id: str) -> dict[str, Any]:
        with self._db.read() as conn:
            row = conn.execute("SELECT * FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
            if row is None:
                raise KeyError(entity_id)
            return entity_from_row(row)

    def list_entities(
        self,
        session_id: str | None = None,
        *,
        status: str | None = None,
        kind: str | None = None,
    ) -> list[dict[str, Any]]:
        query, params = build_entity_list_query(session_id, status, kind)
        with self._db.read() as conn:
            if session_id is not None:
                self._db.require_session(session_id)
            rows = conn.execute(query, params).fetchall()
            return [entity_from_row(row) for row in rows]

    def update_entity(self, entity_id: str, changes: dict[str, Any]) -> dict[str, Any]:
        _validate_editable_fields(changes, _ENTITY_EDITABLE, "world entity")
        values = prepare_entity_updates(changes, datetime.now(UTC).isoformat())
        row = self._apply_row_update("world_entities", entity_id, values)
        return entity_from_row(row)

    def delete_entity(self, entity_id: str) -> None:
        with self._db.transaction() as conn:
            cursor = conn.execute("DELETE FROM world_entities WHERE id = ?", (entity_id,))
            if cursor.rowcount == 0:
                raise KeyError(entity_id)

    def create_note(self, *, session_id: str, title: str, content: str = "") -> dict[str, Any]:
        note_id = str(uuid4())
        now = datetime.now(UTC)
        now_text = now.isoformat()
        with self._db.transaction() as conn:
            self._db.require_session(session_id)
            conn.execute(
                "INSERT INTO campaign_notes "
                "(id, session_id, title, content, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (note_id, session_id, title, content, now_text, now_text),
            )
        return {
            "id": note_id,
            "session_id": session_id,
            "title": title,
            "content": content,
            "created_at": now,
            "updated_at": now,
        }

    def get_note(self, note_id: str) -> dict[str, Any]:
        with self._db.read() as conn:
            row = conn.execute("SELECT * FROM campaign_notes WHERE id = ?", (note_id,)).fetchone()
            if row is None:
                raise KeyError(note_id)
            return note_from_row(row)

    def list_notes(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM campaign_notes WHERE session_id = ? "
                "ORDER BY updated_at DESC, id ASC",
                (session_id,),
            ).fetchall()
            return [note_from_row(row) for row in rows]

    def update_note(self, note_id: str, changes: dict[str, Any]) -> dict[str, Any]:
        _validate_editable_fields(changes, _NOTE_EDITABLE, "campaign note")
        values = prepare_note_updates(changes, datetime.now(UTC).isoformat())
        row = self._apply_row_update("campaign_notes", note_id, values)
        return note_from_row(row)

    def delete_note(self, note_id: str) -> None:
        with self._db.transaction() as conn:
            cursor = conn.execute("DELETE FROM campaign_notes WHERE id = ?", (note_id,))
            if cursor.rowcount == 0:
                raise KeyError(note_id)
