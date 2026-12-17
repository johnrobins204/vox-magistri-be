"""SqliteDatabase lifecycle ownership (SPEC-0066 WP-2, T-2.1..T-2.3)."""

import sqlite3
import threading
from contextlib import closing

import pytest

from app.repos import SqliteSessionStore
from app.repos.db import INTERRUPTED_ERROR, SqliteDatabase
from app.repos.messages import SqliteMessageRepo
from app.repos.sessions import SqliteSessionRepo
from app.repos.turns import SqliteTurnRepo
from app.repos.world import SqliteWorldRepo

pytestmark = pytest.mark.regression


def _insert_interrupted_message(path: str) -> None:
    db = SqliteDatabase(path)
    try:
        with db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at) VALUES ('s', '2026-01-01T00:00:00+00:00')"
            )
            conn.execute(
                "INSERT INTO messages "
                "(session_id, id, role, content, status, meta, created_at, updated_at) "
                "VALUES ('s', 'm-secret', 'user', 'secret content', 'running', "
                "'{\"kept\": true}', '2026-01-01T00:00:01+00:00', "
                "'2026-01-01T00:00:02+00:00')"
            )
    finally:
        db.close()


def test_database_recovery_is_count_only_and_idempotent(tmp_path, caplog):
    path = str(tmp_path / "recovery.db")
    _insert_interrupted_message(path)

    first = SqliteDatabase(path)
    with first.read() as conn:
        recovered = conn.execute("SELECT status, meta, updated_at FROM messages").fetchone()
    first.close()

    assert recovered["status"] == "error"
    assert '"error": "' + INTERRUPTED_ERROR + '"' in recovered["meta"]
    assert recovered["updated_at"] > "2026-01-01T00:00:02+00:00"
    records = [r for r in caplog.records if r.getMessage() == "store.recovered_interrupted"]
    assert len(records) == 1
    assert records[0].count == 1
    assert "m-secret" not in caplog.text
    assert "secret content" not in caplog.text

    second = SqliteDatabase(path)
    with second.read() as conn:
        assert tuple(
            conn.execute("SELECT status, meta, updated_at FROM messages").fetchone()
        ) == tuple(recovered)
    second.close()
    assert len([r for r in caplog.records if r.getMessage() == "store.recovered_interrupted"]) == 1


def test_database_uses_one_connection_and_lock_across_repositories_and_facade():
    facade = SqliteSessionStore(":memory:")
    db = facade._db
    repositories = (
        SqliteMessageRepo(db),
        SqliteSessionRepo(db),
        SqliteWorldRepo(db),
        SqliteTurnRepo(db),
    )

    assert facade._sessions._db is db
    assert facade._messages._db is db
    assert facade._turns._db is db
    assert facade._world._db is db
    assert all(repository._db is db for repository in repositories)

    observed: list[int] = []
    barrier = threading.Barrier(6)

    def inspect_transaction(index: int) -> None:
        barrier.wait(timeout=5)
        with db.transaction() as conn:
            observed.append(id(conn))

    threads = [threading.Thread(target=inspect_transaction, args=(i,)) for i in range(5)]
    for thread in threads:
        thread.start()
    barrier.wait(timeout=5)
    for thread in threads:
        thread.join(timeout=10)

    assert not any(thread.is_alive() for thread in threads)
    assert observed == [id(db.conn)] * 5
    facade.close()
    with pytest.raises(sqlite3.ProgrammingError):
        db.conn.execute("SELECT 1")


def test_facade_close_delegates_exactly_once(monkeypatch):
    database = SqliteDatabase(":memory:")
    calls = 0
    close = database.close

    def counted_close() -> None:
        nonlocal calls
        calls += 1
        close()

    monkeypatch.setattr(database, "close", counted_close)
    store = SqliteSessionStore.__new__(SqliteSessionStore)
    store._db = database
    store._closed = False

    store.close()
    store.close()

    assert calls == 1


def test_database_close_does_not_reopen_connection(tmp_path):
    path = str(tmp_path / "closed.db")
    db = SqliteDatabase(path)
    conn = db.conn
    db.close()

    with pytest.raises(sqlite3.ProgrammingError):
        conn.execute("SELECT 1")
    with closing(sqlite3.connect(path)) as raw:
        assert raw.execute("PRAGMA user_version").fetchone()[0] == 15
