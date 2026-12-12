"""SQLite repository for canonical character records."""

import json
import sqlite3
from typing import Any

from app.models.character.character import Character
from app.repos.db import SqliteDatabase


class SqliteCharacterRepo:
    """Read validated, freshly decoded character records."""

    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db

    def get_character_by_id(self, character_id: str) -> dict[str, Any]:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT data FROM characters WHERE id = ?",
                (character_id,),
            ).fetchone()
        if row is None:
            raise KeyError(character_id)
        return Character.model_validate(json.loads(row["data"])).model_dump(mode="json")

    def get_session_character(
        self,
        conn: sqlite3.Connection,
        session_id: str,
    ) -> dict[str, Any] | None:
        session = conn.execute(
            "SELECT 1 FROM sessions WHERE id = ?",
            (session_id,),
        ).fetchone()
        if session is None:
            raise KeyError(session_id)
        row = conn.execute(
            "SELECT characters.data FROM session_characters "
            "JOIN characters ON characters.id = session_characters.character_id "
            "WHERE session_characters.session_id = ?",
            (session_id,),
        ).fetchone()
        if row is None:
            return None
        return Character.model_validate(json.loads(row["data"])).model_dump(mode="json")

    def create_session_character(
        self,
        conn: sqlite3.Connection,
        session_id: str,
        character_data: dict[str, object],
        character_text: str,
        timestamp: str,
    ) -> None:
        character_id = character_data["id"]
        conn.execute(
            "INSERT INTO characters (id, data, created_at, updated_at) "
            "VALUES (?, ?, ?, ?) "
            "ON CONFLICT(id) DO UPDATE SET data = excluded.data, "
            "updated_at = excluded.updated_at",
            (character_id, character_text, timestamp, timestamp),
        )
        conn.execute(
            "INSERT INTO session_characters (session_id, character_id) VALUES (?, ?)",
            (session_id, character_id),
        )

    def update_session_character(
        self,
        conn: sqlite3.Connection,
        session_id: str,
        character_data: dict[str, object],
        character_text: str,
        timestamp: str,
    ) -> None:
        row = conn.execute(
            "SELECT character_id FROM session_characters WHERE session_id = ?",
            (session_id,),
        ).fetchone()
        if row is None or row["character_id"] != character_data["id"]:
            raise ValueError("character target does not belong to this session")
        cursor = conn.execute(
            "UPDATE characters SET data = ?, updated_at = ? WHERE id = ?",
            (character_text, timestamp, character_data["id"]),
        )
        if cursor.rowcount == 0:
            raise KeyError(character_data["id"])

    def list_characters(self) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute("SELECT data FROM characters ORDER BY id").fetchall()
        return [
            Character.model_validate(json.loads(row["data"])).model_dump(mode="json")
            for row in rows
        ]
