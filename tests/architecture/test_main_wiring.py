"""app/main.py honours database.url and fails loudly on unsupported URLs (SPEC-0005 WP-5).

Tests call main() directly: logging is a no-op, uvicorn is never started and every store
lives under pytest's tmp_path.
"""

import types

import pytest
from fastapi.testclient import TestClient

from app import main as main_module
from app.factory import create_app
from app.repos import SqliteSessionStore
from app.services.build_services import build_services


def _settings(url: str):
    return types.SimpleNamespace(
        database=types.SimpleNamespace(url=url),
        server=types.SimpleNamespace(host="127.0.0.1", port=5000),
        logging=types.SimpleNamespace(log_dir="logs"),
    )


@pytest.fixture
def no_logs_no_server(monkeypatch):
    monkeypatch.setattr(main_module, "init_logging", lambda **kwargs: None)

    async def _fake_uvicorn(app, host, port, reload=False):
        return None

    monkeypatch.setattr(main_module, "_run_uvicorn", _fake_uvicorn)
    return monkeypatch


def test_main_honours_database_url_and_seed_persists(tmp_path, no_logs_no_server):
    db = tmp_path / "m.db"
    no_logs_no_server.setattr(
        main_module, "get_settings", lambda: _settings(f"sqlite:///{tmp_path}/m.db")
    )
    assert not db.exists()

    assert main_module.main(["--no-tools", "--seed"]) == 0
    assert db.exists()

    store = SqliteSessionStore(str(db))
    try:
        assert len(store.list_messages("demo")) == 1
    finally:
        store.close()

    # A restart with --seed against the same file must not collide or duplicate the demo.
    assert main_module.main(["--no-tools", "--seed"]) == 0

    store = SqliteSessionStore(str(db))
    try:
        messages = store.list_messages("demo")
        assert len(messages) == 1
        assert messages[0]["id"] == "msg-1"
    finally:
        store.close()


def test_main_rejects_non_sqlite_url(no_logs_no_server):
    no_logs_no_server.setattr(main_module, "get_settings", lambda: _settings("postgresql://h/db"))

    def _must_not_be_reached(*args, **kwargs):
        pytest.fail("main() reached service construction or uvicorn with an unsupported URL")

    no_logs_no_server.setattr(main_module, "build_services", _must_not_be_reached)
    no_logs_no_server.setattr(main_module, "_run_uvicorn", _must_not_be_reached)

    with pytest.raises(ValueError, match=".+"):
        main_module.main(["--no-tools"])


def test_cli_uses_typed_server_defaults_and_explicit_arguments_win(monkeypatch):
    settings = _settings("sqlite:///:memory:")
    settings.server.host = "settings-host"
    settings.server.port = 6100
    monkeypatch.setattr(main_module, "get_settings", lambda: settings)
    monkeypatch.setenv("DND_HOST", "legacy-host")
    monkeypatch.setenv("DND_PORT", "6200")

    defaults = main_module.parse_args([])
    explicit = main_module.parse_args(["--host", "cli-host", "--port", "6300"])

    assert defaults.host == "settings-host"
    assert defaults.port == 6100
    assert explicit.host == "cli-host"
    assert explicit.port == 6300


def test_main_uses_typed_logging_directory(tmp_path, monkeypatch):
    settings = _settings(f"sqlite:///{tmp_path}/logging.db")
    settings.logging.log_dir = "typed-logs"
    monkeypatch.setattr(main_module, "get_settings", lambda: settings)
    logging_calls = []
    uvicorn_calls = []
    monkeypatch.setattr(
        main_module,
        "init_logging",
        lambda **kwargs: logging_calls.append(kwargs),
    )

    async def _fake_uvicorn(app, host, port, reload=False):
        uvicorn_calls.append((host, port, reload))

    monkeypatch.setattr(main_module, "_run_uvicorn", _fake_uvicorn)

    assert main_module.main(["--no-tools"]) == 0

    assert logging_calls == [{"log_dir": "typed-logs", "debug_enabled": False}]
    assert uvicorn_calls == [("127.0.0.1", 5000, False)]


def test_app_shutdown_closes_the_shared_repository_facade_once(monkeypatch):
    repos = main_module.make_default_repos()
    services = build_services(repos, enable_tool_discovery=False)
    calls = 0
    close = repos["session"].close

    def counted_close() -> None:
        nonlocal calls
        calls += 1
        close()

    monkeypatch.setattr(repos["session"], "close", counted_close)
    with TestClient(create_app(services=services)):
        assert calls == 0

    assert calls == 1
