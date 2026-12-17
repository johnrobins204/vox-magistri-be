"""SQLite connection management, schema migrations, and startup recovery."""

import json
import sqlite3
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime

from app.models.character.character import Character
from app.repos.repo_helpers import merge_message_meta
from app.services.logger import get_logger

logger = get_logger(__name__)

INTERRUPTED_ERROR = "interrupted by server restart"

_MIGRATIONS: list[tuple[int, str, str | None, str]] = [
    (2, "sessions", "character", "ALTER TABLE sessions ADD COLUMN character TEXT"),
    (
        3,
        "world_entities",
        None,
        "CREATE TABLE IF NOT EXISTS world_entities ("
        "id TEXT PRIMARY KEY, session_id TEXT REFERENCES sessions(id), kind TEXT NOT NULL, "
        "name TEXT NOT NULL, aliases TEXT NOT NULL DEFAULT '[]', "
        "notes TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'canon', "
        "created_at TEXT NOT NULL, updated_at TEXT NOT NULL)",
    ),
    (4, "messages", "canon", "ALTER TABLE messages ADD COLUMN canon INTEGER DEFAULT 1"),
    (5, "world_entities", "evidence", "ALTER TABLE world_entities ADD COLUMN evidence TEXT"),
    (6, "sessions", "encounter", "ALTER TABLE sessions ADD COLUMN encounter TEXT"),
    (
        7,
        "campaign_notes",
        None,
        "CREATE TABLE IF NOT EXISTS campaign_notes ("
        "id TEXT PRIMARY KEY, session_id TEXT NOT NULL REFERENCES sessions(id), "
        "title TEXT NOT NULL, content TEXT NOT NULL, "
        "created_at TEXT NOT NULL, updated_at TEXT NOT NULL)",
    ),
    (
        8,
        "mutation_audit",
        None,
        "CREATE TABLE IF NOT EXISTS mutation_audit ("
        "id TEXT PRIMARY KEY, timestamp TEXT NOT NULL, source TEXT NOT NULL, "
        "command TEXT NOT NULL, session_id TEXT NOT NULL REFERENCES sessions(id), "
        "target_type TEXT NOT NULL, target_id TEXT NOT NULL, outcome TEXT NOT NULL, "
        "reason TEXT NOT NULL)",
    ),
    (9, "sessions", "campaign_prompt", "ALTER TABLE sessions ADD COLUMN campaign_prompt TEXT"),
    (
        10,
        "session_campaign_entities",
        None,
        "CREATE TABLE IF NOT EXISTS session_campaign_entities ("
        "session_id TEXT NOT NULL REFERENCES sessions(id) ON DELETE CASCADE, "
        "entity_id TEXT NOT NULL REFERENCES world_entities(id) ON DELETE CASCADE, "
        "position INTEGER NOT NULL, PRIMARY KEY (session_id, entity_id), "
        "UNIQUE (session_id, position))",
    ),
    (11, "sessions", "turn_draft", "ALTER TABLE sessions ADD COLUMN turn_draft TEXT"),
    (
        12,
        "committed_turns",
        None,
        "CREATE TABLE IF NOT EXISTS committed_turns ("
        "id TEXT PRIMARY KEY, session_id TEXT NOT NULL REFERENCES sessions(id), "
        "draft_id TEXT NOT NULL, revision INTEGER NOT NULL, identity TEXT NOT NULL UNIQUE, "
        "turn TEXT NOT NULL, committed_at TEXT NOT NULL)",
    ),
    (
        13,
        "committed_turn_display",
        None,
        "CREATE TABLE IF NOT EXISTS committed_turn_display ("
        "session_id TEXT NOT NULL REFERENCES sessions(id), turn_identity TEXT NOT NULL, "
        "status TEXT NOT NULL, narration TEXT, display_error TEXT, "
        "retryable INTEGER NOT NULL DEFAULT 0, declaration_message_id TEXT, "
        "reply_message_id TEXT, updated_at TEXT NOT NULL, "
        "PRIMARY KEY (session_id, turn_identity))",
    ),
    (
        14,
        "characters",
        None,
        "CREATE TABLE IF NOT EXISTS characters ("
        "id TEXT PRIMARY KEY, data TEXT NOT NULL, "
        "created_at TEXT NOT NULL, updated_at TEXT NOT NULL)",
    ),
    (
        15,
        "session_characters",
        None,
        "CREATE TABLE IF NOT EXISTS session_characters ("
        "session_id TEXT PRIMARY KEY REFERENCES sessions(id), "
        "character_id TEXT NOT NULL REFERENCES characters(id))",
    ),
]


class SqliteDatabase:
    """Thread-safe SQLite database handle shared across domain repositories.

    Owns connection setup, foreign-key enforcement, incremental schema
    migrations, and startup recovery of interrupted messages.
    """

    def __init__(self, path: str) -> None:
        self._conn = sqlite3.connect(path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._lock = threading.Lock()
        self._closed = False
        with self._lock:
            self._conn.execute("PRAGMA foreign_keys = ON")
            start = self._conn.execute("PRAGMA user_version").fetchone()[0]
            if start > _MIGRATIONS[-1][0]:
                logger.warning("store.schema_newer_than_code", extra={"version": start})
                return
            self._init_base_tables()
            self._migrate()
            self._recover_interrupted()

    @property
    def conn(self) -> sqlite3.Connection:
        return self._conn

    @property
    def lock(self) -> threading.Lock:
        return self._lock

    @contextmanager
    def read(self) -> Iterator[sqlite3.Connection]:
        """Acquire the database lock for read-only queries."""
        with self._lock:
            yield self._conn

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        """Acquire the database lock and run statements inside a transaction."""
        with self._lock, self._conn:
            yield self._conn

    def require_session(self, session_id: str) -> None:
        """Raise KeyError if the session does not exist.

        Caller must already hold ``self.lock`` (e.g., via ``read()`` or ``transaction()``).
        """
        exists = self._conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
        if exists is None:
            raise KeyError(session_id)

    def _init_base_tables(self) -> None:
        with self._conn:
            self._conn.execute(
                "CREATE TABLE IF NOT EXISTS sessions ("
                "id TEXT PRIMARY KEY, created_at TEXT NOT NULL)"
            )
            self._conn.execute(
                "CREATE TABLE IF NOT EXISTS messages ("
                "seq INTEGER PRIMARY KEY, "
                "session_id TEXT NOT NULL REFERENCES sessions(id), "
                "id TEXT NOT NULL, "
                "client_message_id TEXT, "
                "role TEXT, "
                "content TEXT, "
                "status TEXT NOT NULL, "
                "meta TEXT NOT NULL, "
                "created_at TEXT NOT NULL, "
                "updated_at TEXT NOT NULL, "
                "UNIQUE(session_id, id))"
            )
            self._conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_messages_client "
                "ON messages(session_id, client_message_id)"
            )

    def _migrate(self) -> None:
        start = self._conn.execute("PRAGMA user_version").fetchone()[0]
        if start > _MIGRATIONS[-1][0]:
            logger.warning("store.schema_newer_than_code", extra={"version": start})
            return
        current = max(start, 1)
        for version, table, column, ddl in _MIGRATIONS:
            if version <= current:
                continue
            try:
                self._conn.execute("BEGIN")
                if column is None:
                    exists = self._conn.execute(
                        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?",
                        (table,),
                    ).fetchone()
                    if exists is None:
                        self._conn.execute(ddl)
                else:
                    columns = {row[1] for row in self._conn.execute(f"PRAGMA table_info({table})")}
                    if column not in columns:
                        self._conn.execute(ddl)
                LATEST_SCHEMA_VERSION = 15
                if version == LATEST_SCHEMA_VERSION:
                    self._backfill_session_characters()
                self._conn.execute(f"PRAGMA user_version = {int(version)}")
                self._conn.commit()
            except Exception:
                self._conn.rollback()
                logger.exception("store.migration_failed", extra={"version": version})
                self._conn.close()
                self._closed = True
                raise
        final = self._conn.execute("PRAGMA user_version").fetchone()[0]
        if final != start:
            logger.info("store.migrated", extra={"from": start, "to": final})

    def _backfill_session_characters(self) -> None:
        """Copy validated legacy session characters into canonical tables."""
        rows = self._conn.execute(
            "SELECT id, character FROM sessions WHERE character IS NOT NULL ORDER BY id"
        ).fetchall()
        migrated: dict[str, dict[str, object]] = {}
        now = datetime.now(UTC).isoformat()
        for row in rows:
            raw = json.loads(row["character"])
            character = Character.model_validate(raw)
            character_id = character.id
            previous = migrated.get(character_id)
            if previous is not None and previous != raw:
                raise ValueError(f"conflicting legacy character id: {character_id}")
            migrated[character_id] = raw

            exists = self._conn.execute(
                "SELECT 1 FROM characters WHERE id = ?", (character_id,)
            ).fetchone()
            if exists is None:
                self._conn.execute(
                    "INSERT INTO characters (id, data, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?)",
                    (
                        character_id,
                        json.dumps(
                            character.model_dump(mode="json"),
                            sort_keys=True,
                            separators=(",", ":"),
                        ),
                        now,
                        now,
                    ),
                )
            self._conn.execute(
                "INSERT INTO session_characters (session_id, character_id) VALUES (?, ?)",
                (row["id"], character_id),
            )

    def _recover_interrupted(self) -> None:
        with self._conn:
            rows = self._conn.execute(
                "SELECT seq, meta FROM messages WHERE status IN ('queued', 'running')"
            ).fetchall()
            for row in rows:
                _, meta_text = merge_message_meta(row["meta"], {"error": INTERRUPTED_ERROR})
                self._conn.execute(
                    "UPDATE messages SET status = 'error', meta = ?, updated_at = ? WHERE seq = ?",
                    (meta_text, datetime.now(UTC).isoformat(), row["seq"]),
                )
        if rows:
            logger.warning("store.recovered_interrupted", extra={"count": len(rows)})

    def close(self) -> None:
        if self._closed:
            return
        with self._lock:
            if self._closed:
                return
            self._conn.close()
            self._closed = True
