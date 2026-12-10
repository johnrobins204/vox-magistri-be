import hashlib
import json
import sqlite3
import threading
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.schemas.turn import TurnDraft, TurnDraftValidation
from app.services.logger import get_logger
from app.services.repo_helpers import (
    audit_from_row,
    build_entity_list_query,
    build_session_state_update,
    build_update,
    committed_turn_display_from_row,
    committed_turn_from_row,
    deepcopy_json,
    entity_from_row,
    merge_message_meta,
    message_from_row,
    note_from_row,
    prepare_character,
    prepare_commit_message_bundle,
    prepare_economy,
    prepare_encounter,
    prepare_entity_updates,
    prepare_message_revision,
    prepare_note_updates,
    prepare_turn_commit_identity,
    prepare_turn_draft_update,
    sqlite_path,
    validate_audit,
    validate_audit_target,
    validate_committed_turn_display,
    validated_turn_draft,
)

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
]


_ENTITY_EDITABLE = frozenset({"name", "kind", "aliases", "notes", "status", "evidence"})
_NOTE_EDITABLE = frozenset({"title", "content"})
_MUTATION_UNSET = object()


class SqliteSessionStore:
    def __init__(self, path: str):
        self._conn = sqlite3.connect(path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._lock = threading.Lock()
        with self._lock:
            self._conn.execute("PRAGMA foreign_keys = ON")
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
            self._migrate()
            self._recover_interrupted()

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
                        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)
                    ).fetchone()
                    if exists is None:
                        self._conn.execute(ddl)
                else:
                    columns = {row[1] for row in self._conn.execute(f"PRAGMA table_info({table})")}
                    if column not in columns:
                        self._conn.execute(ddl)
                self._conn.execute(f"PRAGMA user_version = {int(version)}")
                self._conn.commit()
            except Exception:
                self._conn.rollback()
                logger.exception("store.migration_failed", extra={"version": version})
                self._conn.close()
                raise
        final = self._conn.execute("PRAGMA user_version").fetchone()[0]
        if final != start:
            logger.info("store.migrated", extra={"from": start, "to": final})

    def _recover_interrupted(self) -> None:
        with self._conn:
            rows = self._conn.execute(
                "SELECT seq, meta FROM messages WHERE status IN ('queued', 'running')"
            ).fetchall()
            for row in rows:
                merged, meta_text = merge_message_meta(row["meta"], {"error": INTERRUPTED_ERROR})
                self._conn.execute(
                    "UPDATE messages SET status = 'error', meta = ?, updated_at = ? WHERE seq = ?",
                    (meta_text, datetime.now(UTC).isoformat(), row["seq"]),
                )
        if rows:
            logger.warning("store.recovered_interrupted", extra={"count": len(rows)})

    def _messages(self, session_id: str) -> list[dict[str, Any]]:
        rows = self._conn.execute(
            "SELECT * FROM messages WHERE session_id = ? ORDER BY seq", (session_id,)
        ).fetchall()
        return [message_from_row(r) for r in rows]

    def get_session(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._lock:
            exists = self._conn.execute(
                "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if exists is None:
                return None
            return self._messages(session_id)

    def create_session(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else json.dumps(character)
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._lock:
            with self._conn:
                self._conn.execute(
                    "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                    "VALUES (?, ?, ?, ?)",
                    (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
                )
                if selected_ids is not None:
                    seen: set[str] = set()
                    position = 0
                    for entity_id in selected_ids:
                        if entity_id in seen:
                            continue
                        seen.add(entity_id)
                        exists = self._conn.execute(
                            "SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)
                        ).fetchone()
                        if exists is None:
                            raise KeyError(entity_id)
                        self._conn.execute(
                            "INSERT INTO session_campaign_entities "
                            "(session_id, entity_id, position) VALUES (?, ?, ?)",
                            (session_id, entity_id, position),
                        )
                        position += 1

    def get_campaign_setup(self, session_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = self._conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def get_encounter(self, session_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else json.loads(row[0])

    def save_encounter(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._lock:
            with self._conn:
                row = self._conn.execute(
                    "SELECT character FROM sessions WHERE id = ?",
                    (session_id,),
                ).fetchone()
                if row is None:
                    raise KeyError(session_id)
                character_text = row[0]
                self._conn.execute(
                    "UPDATE sessions SET encounter = ?, character = ? WHERE id = ?",
                    (
                        encounter_text,
                        character_text,
                        session_id,
                    ),
                )
        return deepcopy_json(encounter_data)

    def get_character(self, session_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else json.loads(row[0])

    def get_turn_draft(self, session_id: str, draft_id: str | None = None) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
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

        with self._lock:
            with self._conn:
                row = self._conn.execute(
                    "SELECT turn_draft FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
                if row is None:
                    raise KeyError(session_id)
                if row["turn_draft"] is not None:
                    current = validated_turn_draft(json.loads(row["turn_draft"]))
                    if current.lifecycle == "active":
                        return current.model_dump(mode="json")
                text = json.dumps(draft_value.model_dump(mode="json"))
                cursor = self._conn.execute(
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
        with self._lock:
            with self._conn:
                row = self._conn.execute(
                    "SELECT turn_draft FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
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
                updated = prepare_turn_draft_update(current, prompt, plan, validation)
                text = json.dumps(updated.model_dump(mode="json"))
                self._conn.execute(
                    "UPDATE sessions SET turn_draft = ? WHERE id = ?", (text, session_id)
                )
        return updated.model_dump(mode="json")

    def _terminalize_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        lifecycle: str,
    ) -> dict[str, Any]:
        if lifecycle not in {"canceled", "committed"}:
            raise ValueError("invalid turn draft lifecycle")
        with self._lock:
            with self._conn:
                row = self._conn.execute(
                    "SELECT turn_draft FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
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
                terminal = current.model_copy(update={"lifecycle": lifecycle}, deep=True)
                text = json.dumps(terminal.model_dump(mode="json"))
                self._conn.execute(
                    "UPDATE sessions SET turn_draft = ? WHERE id = ?", (text, session_id)
                )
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
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM committed_turns WHERE session_id = ? "
                "AND (id = ? OR draft_id = ? OR identity = ?)",
                (session_id, turn_identity, turn_identity, turn_identity),
            ).fetchone()
            if row is None:
                return None
            replayed = committed_turn_from_row(row)
            digest = hashlib.sha256(f"{session_id}:{replayed['identity']}".encode()).hexdigest()[
                :24
            ]
            receipt_id = f"turn-receipt-{digest}"
            final_intent_id = f"turn-final-{digest}"
            receipt_row = self._conn.execute(
                "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                (session_id, receipt_id),
            ).fetchone()
            replay_receipt_identity = f"receipt:{replayed['identity']}"
            replay_evidence: dict[str, Any] | None = None
            if receipt_row is not None:
                receipt_meta = json.loads(receipt_row["meta"])
                replay_receipt_identity = receipt_meta.get(
                    "receipt_identity", replay_receipt_identity
                )
                evidence = receipt_meta.get("evidence")
                if isinstance(evidence, dict):
                    replay_evidence = deepcopy_json(evidence)
            replayed["receipt"] = {
                "identity": replay_receipt_identity,
                "turn_identity": replayed["identity"],
                "message_id": receipt_id,
                "final_intent_message_id": final_intent_id,
            }
            if replay_evidence is not None:
                replayed["receipt"]["evidence"] = replay_evidence
            return replayed

    def list_committed_turns(self, session_id: str) -> list[dict[str, Any]]:
        with self._lock:
            if (
                self._conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
                is None
            ):
                raise KeyError(session_id)
            rows = self._conn.execute(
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
        with self._lock:
            with self._conn:
                owned = self._conn.execute(
                    "SELECT 1 FROM committed_turns WHERE session_id = ? AND identity = ?",
                    (session_id, turn_identity),
                ).fetchone()
                if owned is None:
                    raise KeyError(turn_identity)
                self._conn.execute(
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
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM committed_turn_display WHERE session_id = ? AND turn_identity = ?",
                (session_id, turn_identity),
            ).fetchone()
            if row is None:
                return None
            return committed_turn_display_from_row(row)

    def _insert_commit_messages(
        self,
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
    ) -> dict[str, str]:
        bundle = prepare_commit_message_bundle(
            session_id,
            identity_text,
            final_intent,
            receipt,
            prepared,
            turn_id=turn_id,
            draft_id=draft_id,
            revision=revision,
            prompt=prompt,
            plan=plan,
            character=character,
            encounter=encounter,
            economy=economy,
            audit=audit,
        )
        final_id = bundle["final_id"]
        receipt_id = bundle["receipt_id"]
        evidence = bundle["evidence"]
        timestamp = datetime.now(UTC).isoformat()
        self._conn.execute(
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
        self._conn.execute(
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
            "evidence": evidence,
        }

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
        character: dict[str, Any] | None | object = _MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = _MUTATION_UNSET,
        economy: dict[str, Any] | None | object = _MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
        final_intent: dict[str, Any] | None = None,
        receipt: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
            raise ValueError("invalid turn session id")
        prepared = (
            immutable_turn
            if immutable_turn is not None
            else prepared_turn if prepared_turn is not None else turn
        )
        draft_id, revision, identity, prepared = prepare_turn_commit_identity(
            prepared, draft_id, revision, identity, commit_identity
        )

        if not isinstance(draft_id, str) or not draft_id or len(draft_id) > 64:
            raise ValueError("invalid turn draft id")
        if not isinstance(revision, int) or revision < 1:
            raise ValueError("invalid turn draft revision")
        if not isinstance(prepared, dict):
            raise ValueError("prepared immutable turn must be a dictionary")

        if isinstance(identity, dict):
            identity_text = json.dumps(identity, sort_keys=True, separators=(",", ":"))
        else:
            if not isinstance(identity, str) or not identity or len(identity) > 128:
                raise ValueError("invalid turn commit identity")
            identity_text = identity

        turn_text = json.dumps(prepared)
        if len(turn_text) > 65536:
            raise ValueError("prepared turn is too large")
        economy_data: dict[str, Any] | None = None
        economy_supplied = economy is not _MUTATION_UNSET
        if economy_supplied:
            economy_data = prepare_economy(economy)
        character_data: dict[str, Any] | None = None
        character_supplied = character is not _MUTATION_UNSET
        character_text: str | None = None
        if character_supplied:
            character_data, character_text = prepare_character(character)
        encounter_data: dict[str, Any] | None = None
        encounter_supplied = encounter is not _MUTATION_UNSET
        encounter_text: str | None = None
        if encounter_supplied:
            encounter_data, encounter_text = prepare_encounter(encounter)
        audit_id: str | None = None
        timestamp = datetime.now(UTC)
        if audit is not None:
            validate_audit(audit)
            if audit["target_type"] not in {"character", "encounter", "economy"}:
                raise ValueError("unsupported turn audit target type")
            audit_id = str(uuid4())

        turn_id = str(uuid4())
        message_ids: dict[str, str] | None = None
        with self._lock:
            with self._conn:
                replay = self._conn.execute(
                    "SELECT * FROM committed_turns WHERE session_id = ? AND identity = ?",
                    (session_id, identity_text),
                ).fetchone()
                if replay is not None:
                    replayed = committed_turn_from_row(replay)
                    if replayed["draft_id"] != draft_id or replayed["revision"] != revision:
                        raise ValueError("commit identity belongs to a different draft")
                    message_ids = {
                        "final_intent_id": f"turn-final-{hashlib.sha256(f'{session_id}:{identity_text}'.encode()).hexdigest()[:24]}",
                        "receipt_id": f"turn-receipt-{hashlib.sha256(f'{session_id}:{identity_text}'.encode()).hexdigest()[:24]}",
                    }
                    receipt_row = self._conn.execute(
                        "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                        (session_id, message_ids["receipt_id"]),
                    ).fetchone()
                    replay_receipt_identity = f"receipt:{identity_text}"
                    replay_evidence: dict[str, Any] | None = None
                    if receipt_row is not None:
                        replay_meta = json.loads(receipt_row["meta"])
                        replay_receipt_identity = replay_meta.get(
                            "receipt_identity", replay_receipt_identity
                        )
                        replay_evidence = replay_meta.get("evidence")
                    replayed["receipt"] = {
                        "identity": replay_receipt_identity,
                        "turn_identity": identity_text,
                        "message_id": message_ids["receipt_id"],
                        "final_intent_message_id": message_ids["final_intent_id"],
                    }
                    if isinstance(replay_evidence, dict):
                        replayed["receipt"]["evidence"] = deepcopy_json(replay_evidence)
                    return replayed
                row = self._conn.execute(
                    "SELECT character, encounter, turn_draft FROM sessions WHERE id = ?",
                    (session_id,),
                ).fetchone()
                if row is None:
                    raise KeyError(session_id)
                if row["turn_draft"] is None:
                    raise KeyError(draft_id)
                draft = validated_turn_draft(json.loads(row["turn_draft"]))
                if draft.draft_id != draft_id:
                    raise ValueError("draft does not belong to this session")
                if draft.revision != revision:
                    raise ValueError("stale turn draft revision")
                if draft.lifecycle != "active":
                    raise ValueError("draft is not active")
                if not draft.validation.valid:
                    raise ValueError("draft validation failed")

                existing_character = (
                    None if row["character"] is None else json.loads(row["character"])
                )
                existing_encounter = (
                    None if row["encounter"] is None else json.loads(row["encounter"])
                )
                if character_supplied:
                    if existing_character is None:
                        raise ValueError("linked session character is required")
                    if character_data["id"] != existing_character["id"]:
                        raise ValueError("character target does not belong to this session")
                if encounter_supplied and encounter_data is not None:
                    if existing_encounter is not None:
                        if encounter_data["id"] != existing_encounter["id"]:
                            raise ValueError("encounter target does not belong to this session")
                if economy_supplied and economy_data is not None:
                    if not isinstance(economy_data, dict):
                        raise ValueError("economy result must be a dictionary")

                turn_draft_text = json.dumps(
                    draft.model_copy(update={"lifecycle": "committed"}, deep=True).model_dump(
                        mode="json"
                    )
                )
                state_query, state_params = build_session_state_update(
                    session_id,
                    turn_draft_text,
                    character_supplied=character_supplied,
                    character_text=character_text,
                    encounter_supplied=encounter_supplied,
                    encounter_text=encounter_text,
                )
                cursor = self._conn.execute(state_query, state_params)
                if cursor.rowcount == 0:
                    raise KeyError(session_id)

                self._conn.execute(
                    "INSERT INTO committed_turns "
                    "(id, session_id, draft_id, revision, identity, turn, committed_at) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (
                        turn_id,
                        session_id,
                        draft_id,
                        revision,
                        identity_text,
                        turn_text,
                        timestamp.isoformat(),
                    ),
                )

                if audit is not None:
                    target_type = audit["target_type"]
                    target_id = audit["target_id"]
                    validate_audit_target(
                        audit,
                        existing_character=existing_character,
                        existing_encounter=existing_encounter,
                        character_supplied=character_supplied,
                        character_data=character_data,
                        encounter_supplied=encounter_supplied,
                        encounter_data=encounter_data,
                        economy_supplied=economy_supplied,
                        economy_data=economy_data,
                    )

                    self._conn.execute(
                        "INSERT INTO mutation_audit "
                        "(id, timestamp, source, command, session_id, target_type, "
                        "target_id, outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (
                            audit_id,
                            timestamp.isoformat(),
                            audit["source"],
                            audit["command"],
                            session_id,
                            target_type,
                            target_id,
                            audit["outcome"],
                            audit["reason"],
                        ),
                    )

                persisted_audit = None
                if audit is not None:
                    audit_row = self._conn.execute(
                        "SELECT * FROM mutation_audit WHERE id = ?", (audit_id,)
                    ).fetchone()
                    if audit_row is not None:
                        persisted_audit = audit_from_row(audit_row)

                message_ids = self._insert_commit_messages(
                    session_id,
                    identity_text,
                    final_intent,
                    receipt,
                    prepared,
                    turn_id=turn_id,
                    draft_id=draft_id,
                    revision=revision,
                    prompt=draft.prompt,
                    plan=draft.plan.model_dump(mode="json"),
                    character=(
                        character_data
                        if character_supplied
                        else (existing_character if isinstance(existing_character, dict) else None)
                    ),
                    encounter=(
                        encounter_data
                        if encounter_supplied
                        else (existing_encounter if isinstance(existing_encounter, dict) else None)
                    ),
                    economy=economy_data if economy_supplied else None,
                    audit=persisted_audit,
                )
        return {
            "id": turn_id,
            "session_id": session_id,
            "draft_id": draft_id,
            "revision": revision,
            "identity": identity_text,
            "turn": deepcopy_json(prepared),
            "economy": deepcopy_json(economy_data) if economy_supplied else None,
            "committed_at": timestamp,
            "receipt": {
                "identity": (
                    receipt["identity"]
                    if isinstance(receipt, dict) and isinstance(receipt.get("identity"), str)
                    else f"receipt:{identity_text}"
                ),
                "turn_identity": identity_text,
                "message_id": (message_ids["receipt_id"] if message_ids is not None else None),
                "final_intent_message_id": (
                    message_ids["final_intent_id"] if message_ids is not None else None
                ),
                "evidence": (
                    deepcopy_json(message_ids["evidence"]) if message_ids is not None else None
                ),
            },
        }

    def commit_mutation(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = _MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = _MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
            raise ValueError("invalid mutation session id")
        if not isinstance(audit, dict):
            raise ValueError("mutation audit is required")
        validate_audit(audit, required=True)

        character_data: dict[str, Any] | None = None
        character_supplied = character is not _MUTATION_UNSET
        if character_supplied:
            character_data, character_text = prepare_character(character)
        else:
            character_text = None
        encounter_data: dict[str, Any] | None = None
        encounter_supplied = encounter is not _MUTATION_UNSET
        if encounter_supplied:
            encounter_data, encounter_text = prepare_encounter(encounter)
        else:
            encounter_text = None
        audit_id = str(uuid4())
        timestamp = datetime.now(UTC)
        timestamp_text = timestamp.isoformat()

        with self._lock:
            with self._conn:
                row = self._conn.execute(
                    "SELECT character, encounter FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
                if row is None:
                    raise KeyError(session_id)

                existing_character = (
                    None if row["character"] is None else json.loads(row["character"])
                )
                existing_encounter = (
                    None if row["encounter"] is None else json.loads(row["encounter"])
                )

                if character_supplied:
                    if existing_character is None:
                        raise ValueError("linked session character is required")
                    existing_character_id = existing_character.get("id")
                    if (
                        existing_character_id is not None
                        and character_data["id"] != existing_character_id
                    ):
                        raise ValueError("character target does not belong to this session")
                if encounter_supplied and encounter_data is not None:
                    if existing_encounter is not None:
                        if encounter_data["id"] != existing_encounter.get("id"):
                            raise ValueError("encounter target does not belong to this session")

                target_type = audit["target_type"]
                target_id = audit["target_id"]
                validate_audit_target(
                    audit,
                    existing_character=existing_character,
                    existing_encounter=existing_encounter,
                    character_supplied=character_supplied,
                    character_data=character_data,
                    encounter_supplied=encounter_supplied,
                    encounter_data=encounter_data,
                    economy_supplied=False,
                    economy_data=None,
                )

                if character_supplied and encounter_supplied:
                    cursor = self._conn.execute(
                        "UPDATE sessions SET character = ?, encounter = ? WHERE id = ?",
                        (character_text, encounter_text, session_id),
                    )
                elif character_supplied:
                    cursor = self._conn.execute(
                        "UPDATE sessions SET character = ? WHERE id = ?",
                        (character_text, session_id),
                    )
                elif encounter_supplied:
                    cursor = self._conn.execute(
                        "UPDATE sessions SET encounter = ? WHERE id = ?",
                        (encounter_text, session_id),
                    )
                else:
                    cursor = None
                if cursor is not None and cursor.rowcount == 0:
                    raise KeyError(session_id)

                self._conn.execute(
                    "INSERT INTO mutation_audit "
                    "(id, timestamp, source, command, session_id, target_type, target_id, "
                    "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        audit_id,
                        timestamp_text,
                        audit["source"],
                        audit["command"],
                        session_id,
                        target_type,
                        target_id,
                        audit["outcome"],
                        audit["reason"],
                    ),
                )

        result_character = (
            deepcopy_json(character_data)
            if character_supplied
            else deepcopy_json(existing_character)
        )
        result_encounter = (
            deepcopy_json(encounter_data)
            if encounter_supplied
            else deepcopy_json(existing_encounter)
        )
        return {
            "character": result_character,
            "encounter": result_encounter,
            "audit": {
                "id": audit_id,
                "timestamp": timestamp,
                "source": audit["source"],
                "command": audit["command"],
                "session_id": session_id,
                "target_type": target_type,
                "target_id": target_id,
                "outcome": audit["outcome"],
                "reason": audit["reason"],
            },
        }

    def save_mutation_result(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = _MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = _MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def list_mutation_audit(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._lock:
            exists = self._conn.execute(
                "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if exists is None:
                raise KeyError(session_id)
            rows = self._conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def list_mutation_audits(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        return self.list_mutation_audit(session_id, limit)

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
        with self._lock:
            with self._conn:
                exists = self._conn.execute(
                    "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
                if exists is None:
                    raise KeyError(session_id)
                self._conn.execute(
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
                        now.isoformat(),
                        now.isoformat(),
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

    def get_message(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def get_by_client_id(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def list_messages(self, session_id: str) -> list[dict[str, Any]]:
        with self._lock:
            return self._messages(session_id)

    def update_message_status(
        self, session_id: str, message_id: str, status: str, meta: dict[str, Any] | None = None
    ) -> None:
        with self._lock:
            with self._conn:
                row = self._conn.execute(
                    "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                    (session_id, message_id),
                ).fetchone()
                if row is None:
                    raise KeyError(message_id)
                _, meta_text = merge_message_meta(row["meta"], meta)
                self._conn.execute(
                    "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                    "WHERE session_id = ? AND id = ?",
                    (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
                )

    def update_message(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        if content is None and canon is None and meta is None:
            raise ValueError("nothing to change")
        if reason not in {"edit", "regenerate"}:
            raise ValueError(f"invalid revision reason: {reason!r}")
        if meta is not None and "revisions" in meta:
            raise ValueError("meta key 'revisions' is reserved")
        with self._lock:
            with self._conn:
                row = self._conn.execute(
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
                    content=content,
                    canon=canon,
                    meta=meta,
                    reason=reason,
                    now=now,
                )
                self._conn.execute(
                    "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                    "WHERE session_id = ? AND id = ?",
                    (new_content, new_canon, meta_text, now, session_id, message_id),
                )
                updated = self._conn.execute(
                    "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                    (session_id, message_id),
                ).fetchone()
                return message_from_row(updated)

    def create_entity(
        self,
        *,
        name: str,
        kind: str = "other",
        aliases: list[str] | None = None,
        notes: str = "",
        status: str = "canon",
        session_id: str | None = None,
        evidence: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        entity_id = str(uuid4())
        aliases_text = json.dumps(aliases or [])
        evidence_text = None if evidence is None else json.dumps(evidence)
        now = datetime.now(UTC)
        with self._lock:
            with self._conn:
                if session_id is not None:
                    exists = self._conn.execute(
                        "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
                    ).fetchone()
                    if exists is None:
                        raise KeyError(session_id)
                self._conn.execute(
                    "INSERT INTO world_entities (id, session_id, kind, name, aliases, notes, "
                    "status, evidence, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        entity_id,
                        session_id,
                        str(kind),
                        name,
                        aliases_text,
                        notes,
                        str(status),
                        evidence_text,
                        now.isoformat(),
                        now.isoformat(),
                    ),
                )
        return {
            "id": entity_id,
            "session_id": session_id,
            "kind": str(kind),
            "name": name,
            "aliases": json.loads(aliases_text),
            "notes": notes,
            "status": str(status),
            "evidence": None if evidence_text is None else json.loads(evidence_text),
            "created_at": now,
            "updated_at": now,
        }

    def get_entity(self, entity_id: str) -> dict[str, Any]:
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM world_entities WHERE id = ?", (entity_id,)
            ).fetchone()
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
        if session_id is not None:
            with self._lock:
                exists = self._conn.execute(
                    "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
                if exists is None:
                    raise KeyError(session_id)
        query, params = build_entity_list_query(session_id, status, kind)
        with self._lock:
            rows = self._conn.execute(query, params).fetchall()
            return [entity_from_row(r) for r in rows]

    def update_entity(self, entity_id: str, changes: dict[str, Any]) -> dict[str, Any]:
        unknown = set(changes) - _ENTITY_EDITABLE
        if unknown:
            raise ValueError(f"world entity fields not editable: {sorted(unknown)}")
        values = prepare_entity_updates(changes, datetime.now(UTC).isoformat())
        query, params = build_update(values, "world_entities", "id")
        with self._lock:
            with self._conn:
                cursor = self._conn.execute(
                    query,
                    [*params, entity_id],
                )
                if cursor.rowcount == 0:
                    raise KeyError(entity_id)
                row = self._conn.execute(
                    "SELECT * FROM world_entities WHERE id = ?", (entity_id,)
                ).fetchone()
            return entity_from_row(row)

    def delete_entity(self, entity_id: str) -> None:
        with self._lock:
            with self._conn:
                cursor = self._conn.execute("DELETE FROM world_entities WHERE id = ?", (entity_id,))
                if cursor.rowcount == 0:
                    raise KeyError(entity_id)

    def create_note(self, *, session_id: str, title: str, content: str = "") -> dict[str, Any]:
        note_id = str(uuid4())
        now = datetime.now(UTC)
        with self._lock:
            with self._conn:
                exists = self._conn.execute(
                    "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
                ).fetchone()
                if exists is None:
                    raise KeyError(session_id)
                self._conn.execute(
                    "INSERT INTO campaign_notes "
                    "(id, session_id, title, content, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (note_id, session_id, title, content, now.isoformat(), now.isoformat()),
                )
        return dict(
            id=note_id,
            session_id=session_id,
            title=title,
            content=content,
            created_at=now,
            updated_at=now,
        )

    def get_note(self, note_id: str) -> dict[str, Any]:
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM campaign_notes WHERE id = ?", (note_id,)
            ).fetchone()
            if row is None:
                raise KeyError(note_id)
            return note_from_row(row)

    def list_notes(self, session_id: str) -> list[dict[str, Any]]:
        with self._lock:
            exists = self._conn.execute(
                "SELECT 1 FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if exists is None:
                raise KeyError(session_id)
            rows = self._conn.execute(
                "SELECT * FROM campaign_notes WHERE session_id = ? "
                "ORDER BY updated_at DESC, id ASC",
                (session_id,),
            ).fetchall()
            return [note_from_row(row) for row in rows]

    def update_note(self, note_id: str, changes: dict[str, Any]) -> dict[str, Any]:
        unknown = set(changes) - _NOTE_EDITABLE
        if unknown:
            raise ValueError(f"campaign note fields not editable: {sorted(unknown)}")
        values = prepare_note_updates(changes, datetime.now(UTC).isoformat())
        query, params = build_update(values, "campaign_notes", "id")
        with self._lock:
            with self._conn:
                cursor = self._conn.execute(
                    query,
                    [*params, note_id],
                )
                if cursor.rowcount == 0:
                    raise KeyError(note_id)
                row = self._conn.execute(
                    "SELECT * FROM campaign_notes WHERE id = ?", (note_id,)
                ).fetchone()
            return note_from_row(row)

    def delete_note(self, note_id: str) -> None:
        with self._lock:
            with self._conn:
                cursor = self._conn.execute("DELETE FROM campaign_notes WHERE id = ?", (note_id,))
                if cursor.rowcount == 0:
                    raise KeyError(note_id)

    def close(self) -> None:
        with self._lock:
            self._conn.close()


def make_default_repos(database_url: str = "sqlite:///:memory:") -> dict[str, Any]:
    store = SqliteSessionStore(sqlite_path(database_url))
    return {"session": store, "world": store}


def seed_sample_data(repos: dict[str, Any]) -> None:
    store = repos["session"]
    if store.get_session("demo") is not None:
        return
    store.create_session("demo")
    store.create_message(
        "demo",
        "msg-1",
        dict(client_message_id=None, role="user", content="Hello world!", meta={}),
    )
