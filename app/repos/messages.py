"""Repository for session message persistence, status updates, and revisions."""

import json
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.repos.db import SqliteDatabase
from app.repos.repo_helpers import (
    MessageRevisionSpec,
    merge_message_meta,
    message_from_row,
    prepare_message_revision,
)
from app.type_defs import MessageUpdateSpec

_VALID_REVISION_REASONS = frozenset({"edit", "regenerate"})


def _validate_message_update(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


class SqliteMessageRepo:
    """SQLite-backed repository for session message CRUD and revision tracking."""

    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db

    def create_message(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = json.dumps(payload.get("meta") or {})
        now = datetime.now(UTC)
        now_text = now.isoformat()
        with self._db.transaction() as conn:
            self._db.require_session(session_id)
            conn.execute(
                "INSERT INTO messages (session_id, id, client_message_id, role, content, "
                "status, meta, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    session_id,
                    message_id,
                    client_message_id,
                    role,
                    content,
                    status,
                    meta_text,
                    now_text,
                    now_text,
                ),
            )
        return {
            "id": message_id,
            "client_message_id": client_message_id,
            "role": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def commit_inference_reply(
        self,
        session_id: str,
        user_message_id: str,
        content: str,
        *,
        meta: dict[str, object] | None = None,
        reply_id: str | None = None,
    ) -> dict[str, Any]:
        """Atomically write/revise the reply and complete its source message."""
        reply_meta = dict(meta or {})
        reply_meta["reply_to"] = user_message_id
        now = datetime.now(UTC)
        now_text = now.isoformat()
        with self._db.transaction() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            existing = None
            for row in rows:
                stored_meta = json.loads(row["meta"])
                if row["role"] == "assistant" and stored_meta.get("reply_to") == user_message_id:
                    existing = row
                    break
            if existing is None:
                committed_reply_id = reply_id or str(uuid4())
                meta_text = json.dumps(reply_meta)
                conn.execute(
                    "INSERT INTO messages "
                    "(session_id, id, client_message_id, role, content, status, meta, "
                    "created_at, updated_at) "
                    "VALUES (?, ?, NULL, 'assistant', ?, 'completed', ?, ?, ?)",
                    (
                        session_id,
                        committed_reply_id,
                        content,
                        meta_text,
                        now_text,
                        now_text,
                    ),
                )
            else:
                committed_reply_id = str(existing["id"])
                new_content, new_canon, meta_text = prepare_message_revision(
                    existing["content"],
                    existing["canon"],
                    existing["meta"],
                    content=content,
                    canon=None,
                    meta=reply_meta,
                    reason="regenerate",
                    now=now_text,
                )
                conn.execute(
                    "UPDATE messages SET content = ?, canon = ?, status = 'completed', "
                    "meta = ?, updated_at = ? WHERE session_id = ? AND id = ?",
                    (
                        new_content,
                        new_canon,
                        meta_text,
                        now_text,
                        session_id,
                        committed_reply_id,
                    ),
                )
            source = conn.execute(
                "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                (session_id, user_message_id),
            ).fetchone()
            if source is None:
                raise KeyError(user_message_id)
            _, source_meta = merge_message_meta(
                source["meta"],
                {"updated_by": "inference_worker"},
            )
            conn.execute(
                "UPDATE messages SET status = 'completed', meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (source_meta, now_text, session_id, user_message_id),
            )
            reply = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, committed_reply_id),
            ).fetchone()
            return message_from_row(reply)

    def get_message(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def get_by_client_id(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def list_messages(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def update_message_status(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            _, meta_text = merge_message_meta(row["meta"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def update_message(
        self,
        session_id: str,
        message_id: str,
        spec: MessageUpdateSpec | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        upd = spec or MessageUpdateSpec(
            content=kwargs.get("content"),
            canon=kwargs.get("canon"),
            meta=kwargs.get("meta"),
            reason=kwargs.get("reason", "edit"),
        )
        _validate_message_update(upd.content, upd.canon, upd.meta, upd.reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(UTC).isoformat()
            new_content, new_canon, meta_text = prepare_message_revision(
                row["content"],
                row["canon"],
                row["meta"],
                MessageRevisionSpec(
                    content=upd.content,
                    canon=upd.canon,
                    meta=upd.meta,
                    reason=upd.reason,
                    now=now,
                ),
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)
