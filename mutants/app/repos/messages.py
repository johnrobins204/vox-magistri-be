"""Repository for session message persistence, status updates, and revisions."""

import json
from datetime import UTC, datetime
from typing import Any

from app.repos.db import SqliteDatabase
from app.repos.repo_helpers import (
    merge_message_meta,
    message_from_row,
    prepare_message_revision,
)

_VALID_REVISION_REASONS = frozenset({"edit", "regenerate"})
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x__validate_message_update__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__validate_message_update__mutmut)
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


def x__validate_message_update__mutmut_orig(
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


def x__validate_message_update__mutmut_1(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None or meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_2(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None or canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_3(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is not None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_4(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is not None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_5(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is not None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_6(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError(None)
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_7(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("XXnothing to changeXX")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_8(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("NOTHING TO CHANGE")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_9(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_10(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(None)
    if meta is not None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_11(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None or "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_12(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is None and "revisions" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_13(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "XXrevisionsXX" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_14(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "REVISIONS" in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_15(
    content: str | None,
    canon: bool | None,
    meta: dict[str, Any] | None,
    reason: str,
) -> None:
    if content is None and canon is None and meta is None:
        raise ValueError("nothing to change")
    if reason not in _VALID_REVISION_REASONS:
        raise ValueError(f"invalid revision reason: {reason!r}")
    if meta is not None and "revisions" not in meta:
        raise ValueError("meta key 'revisions' is reserved")


def x__validate_message_update__mutmut_16(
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
        raise ValueError(None)


def x__validate_message_update__mutmut_17(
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
        raise ValueError("XXmeta key 'revisions' is reservedXX")


def x__validate_message_update__mutmut_18(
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
        raise ValueError("META KEY 'REVISIONS' IS RESERVED")

mutants_x__validate_message_update__mutmut['_mutmut_orig'] = x__validate_message_update__mutmut_orig # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_1'] = x__validate_message_update__mutmut_1 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_2'] = x__validate_message_update__mutmut_2 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_3'] = x__validate_message_update__mutmut_3 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_4'] = x__validate_message_update__mutmut_4 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_5'] = x__validate_message_update__mutmut_5 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_6'] = x__validate_message_update__mutmut_6 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_7'] = x__validate_message_update__mutmut_7 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_8'] = x__validate_message_update__mutmut_8 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_9'] = x__validate_message_update__mutmut_9 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_10'] = x__validate_message_update__mutmut_10 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_11'] = x__validate_message_update__mutmut_11 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_12'] = x__validate_message_update__mutmut_12 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_13'] = x__validate_message_update__mutmut_13 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_14'] = x__validate_message_update__mutmut_14 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_15'] = x__validate_message_update__mutmut_15 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_16'] = x__validate_message_update__mutmut_16 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_17'] = x__validate_message_update__mutmut_17 # type: ignore # mutmut generated
mutants_x__validate_message_update__mutmut['x__validate_message_update__mutmut_18'] = x__validate_message_update__mutmut_18 # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class SqliteMessageRepo:
    """SQLite-backed repository for session message CRUD and revision tracking."""

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁ__init____mutmut)
    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db

    def xǁSqliteMessageRepoǁ__init____mutmut_orig(self, db: SqliteDatabase) -> None:
        self._db = db

    def xǁSqliteMessageRepoǁ__init____mutmut_1(self, db: SqliteDatabase) -> None:
        self._db = None

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁcreate_message__mutmut)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_orig(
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_1(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "XXqueuedXX",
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_2(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "QUEUED",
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_3(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = None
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_4(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get(None)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_5(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("XXclient_message_idXX")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_6(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("CLIENT_MESSAGE_ID")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_7(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = None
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_8(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get(None, "user")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_9(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", None)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_10(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("user")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_11(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", )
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_12(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("XXroleXX", "user")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_13(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("ROLE", "user")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_14(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "XXuserXX")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_15(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "USER")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_16(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = None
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_17(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get(None)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_18(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("XXcontentXX")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_19(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("CONTENT")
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_20(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = None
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_21(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = json.dumps(None)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_22(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = json.dumps(payload.get("meta") and {})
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_23(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = json.dumps(payload.get(None) or {})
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_24(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = json.dumps(payload.get("XXmetaXX") or {})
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_25(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        client_message_id = payload.get("client_message_id")
        role = payload.get("role", "user")
        content = payload.get("content")
        meta_text = json.dumps(payload.get("META") or {})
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_26(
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
        now = None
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_27(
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
        now = datetime.now(None)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_28(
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
        now_text = None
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_29(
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
            self._db.require_session(None)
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_30(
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
                None,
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_31(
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
                None,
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_32(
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_33(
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_34(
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
                "XXINSERT INTO messages (session_id, id, client_message_id, role, content, XX"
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_35(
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
                "insert into messages (session_id, id, client_message_id, role, content, "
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_36(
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
                "INSERT INTO MESSAGES (SESSION_ID, ID, CLIENT_MESSAGE_ID, ROLE, CONTENT, "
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_37(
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
                "XXstatus, meta, created_at, updated_at) XX"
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_38(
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
                "STATUS, META, CREATED_AT, UPDATED_AT) "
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_39(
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
                "XXVALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)XX",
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_40(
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
                "values (?, ?, ?, ?, ?, ?, ?, ?, ?)",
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

    def xǁSqliteMessageRepoǁcreate_message__mutmut_41(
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
            "XXidXX": message_id,
            "client_message_id": client_message_id,
            "role": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_42(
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
            "ID": message_id,
            "client_message_id": client_message_id,
            "role": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_43(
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
            "XXclient_message_idXX": client_message_id,
            "role": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_44(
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
            "CLIENT_MESSAGE_ID": client_message_id,
            "role": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_45(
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
            "XXroleXX": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_46(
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
            "ROLE": role,
            "content": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_47(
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
            "XXcontentXX": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_48(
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
            "CONTENT": content,
            "status": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_49(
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
            "XXstatusXX": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_50(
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
            "STATUS": status,
            "meta": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_51(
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
            "XXmetaXX": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_52(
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
            "META": json.loads(meta_text),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_53(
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
            "meta": json.loads(None),
            "created_at": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_54(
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
            "XXcreated_atXX": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_55(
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
            "CREATED_AT": now,
            "updated_at": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_56(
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
            "XXupdated_atXX": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_57(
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
            "UPDATED_AT": now,
            "canon": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_58(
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
            "XXcanonXX": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_59(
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
            "CANON": True,
        }

    def xǁSqliteMessageRepoǁcreate_message__mutmut_60(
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
            "canon": False,
        }

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁget_message__mutmut)
    def get_message(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_orig(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_1(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = None
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_2(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                None,
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_3(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                None,
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_4(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_5(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_6(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "XXSELECT * FROM messages WHERE session_id = ? AND id = ?XX",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_7(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "select * from messages where session_id = ? and id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_8(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM MESSAGES WHERE SESSION_ID = ? AND ID = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_9(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if (row is None) and False else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_10(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if (row is None) or True else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_11(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is not None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_message__mutmut_12(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return None if row is None else message_from_row(None)

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut)
    def get_by_client_id(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_orig(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_1(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = None
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_2(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                None,
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_3(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                None,
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_4(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_5(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_6(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "XXSELECT * FROM messages WHERE session_id = ? AND client_message_id = ? XX"
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_7(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "select * from messages where session_id = ? and client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_8(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM MESSAGES WHERE SESSION_ID = ? AND CLIENT_MESSAGE_ID = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_9(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "XXORDER BY seq LIMIT 1XX",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_10(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "order by seq limit 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_11(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY SEQ LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_12(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if (row is None) and False else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_13(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if (row is None) or True else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_14(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is not None else message_from_row(row)

    def xǁSqliteMessageRepoǁget_by_client_id__mutmut_15(self, session_id: str, client_message_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND client_message_id = ? "
                "ORDER BY seq LIMIT 1",
                (session_id, client_message_id),
            ).fetchone()
            return None if row is None else message_from_row(None)

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁlist_messages__mutmut)
    def list_messages(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_orig(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_1(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = None
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_2(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                None,
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_3(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                None,
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_4(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_5(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_6(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "XXSELECT * FROM messages WHERE session_id = ? ORDER BY seqXX",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_7(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "select * from messages where session_id = ? order by seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_8(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM MESSAGES WHERE SESSION_ID = ? ORDER BY SEQ",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteMessageRepoǁlist_messages__mutmut_9(self, session_id: str) -> list[dict[str, Any]]:
        with self._db.read() as conn:
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(None) for row in rows]

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut)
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_orig(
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_1(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = None
            if row is None:
                raise KeyError(message_id)
            _, meta_text = merge_message_meta(row["meta"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_2(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                None,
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_3(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                None,
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            _, meta_text = merge_message_meta(row["meta"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_4(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_5(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT meta FROM messages WHERE session_id = ? AND id = ?",
                ).fetchone()
            if row is None:
                raise KeyError(message_id)
            _, meta_text = merge_message_meta(row["meta"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_6(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                "XXSELECT meta FROM messages WHERE session_id = ? AND id = ?XX",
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_7(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                "select meta from messages where session_id = ? and id = ?",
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_8(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT META FROM MESSAGES WHERE SESSION_ID = ? AND ID = ?",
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

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_9(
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
            if row is not None:
                raise KeyError(message_id)
            _, meta_text = merge_message_meta(row["meta"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_10(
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
                raise KeyError(None)
            _, meta_text = merge_message_meta(row["meta"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_11(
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
            _, meta_text = None
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_12(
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
            _, meta_text = merge_message_meta(None, meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_13(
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
            _, meta_text = merge_message_meta(row["meta"], None)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_14(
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
            _, meta_text = merge_message_meta(meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_15(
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
            _, meta_text = merge_message_meta(row["meta"], )
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_16(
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
            _, meta_text = merge_message_meta(row["XXmetaXX"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_17(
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
            _, meta_text = merge_message_meta(row["META"], meta)
            conn.execute(
                "UPDATE messages SET status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_18(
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
                None,
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_19(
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
                None,
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_20(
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
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_21(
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
                )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_22(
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
                "XXUPDATE messages SET status = ?, meta = ?, updated_at = ? XX"
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_23(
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
                "update messages set status = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_24(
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
                "UPDATE MESSAGES SET STATUS = ?, META = ?, UPDATED_AT = ? "
                "WHERE session_id = ? AND id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_25(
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
                "XXWHERE session_id = ? AND id = ?XX",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_26(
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
                "where session_id = ? and id = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_27(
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
                "WHERE SESSION_ID = ? AND ID = ?",
                (status, meta_text, datetime.now(UTC).isoformat(), session_id, message_id),
            )

    def xǁSqliteMessageRepoǁupdate_message_status__mutmut_28(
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
                (status, meta_text, datetime.now(None).isoformat(), session_id, message_id),
            )

    @_mutmut_mutated(mutants_xǁSqliteMessageRepoǁupdate_message__mutmut)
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
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_orig(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_1(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "XXeditXX",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_2(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "EDIT",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_3(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(None, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_4(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, None, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_5(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, None, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_6(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, None)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_7(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_8(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_9(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_10(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, )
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_11(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = None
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_12(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                None,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_13(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                None,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_14(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_15(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_16(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "XXSELECT * FROM messages WHERE session_id = ? AND id = ?XX",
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_17(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "select * from messages where session_id = ? and id = ?",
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_18(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM MESSAGES WHERE SESSION_ID = ? AND ID = ?",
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_19(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is not None:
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_20(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(None)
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_21(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = None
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_22(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(None).isoformat()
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_23(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(UTC).isoformat()
            new_content, new_canon, meta_text = None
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_24(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(UTC).isoformat()
            new_content, new_canon, meta_text = prepare_message_revision(
                None,
                row["canon"],
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_25(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                None,
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_26(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                None,
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_27(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=None,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_28(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=None,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_29(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=None,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_30(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=None,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_31(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=None,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_32(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(UTC).isoformat()
            new_content, new_canon, meta_text = prepare_message_revision(
                row["canon"],
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_33(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_34(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_35(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_36(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_37(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_38(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_39(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_40(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(UTC).isoformat()
            new_content, new_canon, meta_text = prepare_message_revision(
                row["XXcontentXX"],
                row["canon"],
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_41(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            if row is None:
                raise KeyError(message_id)
            now = datetime.now(UTC).isoformat()
            new_content, new_canon, meta_text = prepare_message_revision(
                row["CONTENT"],
                row["canon"],
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_42(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                row["XXcanonXX"],
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_43(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                row["CANON"],
                row["meta"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_44(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                row["XXmetaXX"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_45(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                row["META"],
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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

    def xǁSqliteMessageRepoǁupdate_message__mutmut_46(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                None,
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_47(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                None,
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_48(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_49(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_50(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "XXUPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? XX"
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_51(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "update messages set content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_52(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE MESSAGES SET CONTENT = ?, CANON = ?, META = ?, UPDATED_AT = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_53(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "XXWHERE session_id = ? AND id = ?XX",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_54(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "where session_id = ? and id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_55(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE SESSION_ID = ? AND ID = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_56(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = None
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_57(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                None,
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_58(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                None,
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_59(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_60(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? AND id = ?",
                ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_61(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "XXSELECT * FROM messages WHERE session_id = ? AND id = ?XX",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_62(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "select * from messages where session_id = ? and id = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_63(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
            )
            conn.execute(
                "UPDATE messages SET content = ?, canon = ?, meta = ?, updated_at = ? "
                "WHERE session_id = ? AND id = ?",
                (new_content, new_canon, meta_text, now, session_id, message_id),
            )
            updated = conn.execute(
                "SELECT * FROM MESSAGES WHERE SESSION_ID = ? AND ID = ?",
                (session_id, message_id),
            ).fetchone()
            return message_from_row(updated)

    def xǁSqliteMessageRepoǁupdate_message__mutmut_64(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        _validate_message_update(content, canon, meta, reason)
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
                content=content,
                canon=canon,
                meta=meta,
                reason=reason,
                now=now,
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
            return message_from_row(None)

mutants_xǁSqliteMessageRepoǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁ__init____mutmut['xǁSqliteMessageRepoǁ__init____mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁ__init____mutmut_1') # type: ignore # mutmut generated

mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_2'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_3'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_4'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_5'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_6'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_7'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_8'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_9'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_10'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_11'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_12'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_13'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_14'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_15'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_16'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_17'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_18'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_19'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_20'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_21'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_22'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_23'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_24'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_25'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_25') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_26'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_26') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_27'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_27') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_28'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_28') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_29'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_29') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_30'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_30') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_31'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_31') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_32'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_32') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_33'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_33') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_34'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_34') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_35'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_35') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_36'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_36') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_37'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_37') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_38'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_38') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_39'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_39') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_40'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_40') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_41'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_41') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_42'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_42') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_43'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_43') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_44'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_44') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_45'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_45') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_46'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_46') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_47'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_47') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_48'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_48') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_49'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_49') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_50'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_50') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_51'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_51') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_52'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_52') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_53'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_53') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_54'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_54') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_55'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_55') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_56'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_56') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_57'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_57') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_58'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_58') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_59'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_59') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁcreate_message__mutmut['xǁSqliteMessageRepoǁcreate_message__mutmut_60'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁcreate_message__mutmut_60') # type: ignore # mutmut generated

mutants_xǁSqliteMessageRepoǁget_message__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_2'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_3'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_4'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_5'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_6'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_7'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_8'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_9'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_10'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_11'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_message__mutmut['xǁSqliteMessageRepoǁget_message__mutmut_12'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_message__mutmut_12') # type: ignore # mutmut generated

mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_2'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_3'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_4'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_5'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_6'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_7'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_8'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_9'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_10'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_11'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_12'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_13'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_14'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁget_by_client_id__mutmut['xǁSqliteMessageRepoǁget_by_client_id__mutmut_15'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁget_by_client_id__mutmut_15') # type: ignore # mutmut generated

mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_2'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_3'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_4'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_5'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_6'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_7'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_8'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁlist_messages__mutmut['xǁSqliteMessageRepoǁlist_messages__mutmut_9'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁlist_messages__mutmut_9') # type: ignore # mutmut generated

mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_2'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_3'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_4'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_5'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_6'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_7'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_8'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_9'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_10'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_11'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_12'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_13'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_14'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_15'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_16'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_17'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_18'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_19'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_20'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_21'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_22'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_23'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_24'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_25'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_25') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_26'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_26') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_27'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_27') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message_status__mutmut['xǁSqliteMessageRepoǁupdate_message_status__mutmut_28'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message_status__mutmut_28') # type: ignore # mutmut generated

mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_1'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_2'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_3'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_4'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_5'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_6'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_7'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_8'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_9'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_10'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_11'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_12'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_13'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_14'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_15'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_16'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_17'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_18'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_19'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_20'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_21'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_22'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_23'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_24'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_25'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_25') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_26'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_26') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_27'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_27') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_28'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_28') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_29'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_29') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_30'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_30') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_31'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_31') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_32'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_32') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_33'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_33') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_34'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_34') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_35'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_35') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_36'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_36') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_37'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_37') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_38'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_38') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_39'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_39') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_40'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_40') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_41'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_41') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_42'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_42') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_43'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_43') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_44'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_44') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_45'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_45') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_46'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_46') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_47'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_47') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_48'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_48') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_49'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_49') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_50'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_50') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_51'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_51') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_52'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_52') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_53'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_53') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_54'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_54') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_55'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_55') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_56'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_56') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_57'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_57') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_58'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_58') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_59'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_59') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_60'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_60') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_61'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_61') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_62'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_62') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_63'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_63') # type: ignore # mutmut generated
mutants_xǁSqliteMessageRepoǁupdate_message__mutmut['xǁSqliteMessageRepoǁupdate_message__mutmut_64'] = _mutmut_get_class_attribute(SqliteMessageRepo, 'xǁSqliteMessageRepoǁupdate_message__mutmut_64') # type: ignore # mutmut generated
