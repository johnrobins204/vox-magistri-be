import logging
import os
from pathlib import Path
from types import SimpleNamespace

from app.services import logger as logger_module

APP_DIR = Path(__file__).resolve().parent.parent / "app"
LOGGER_MODULE = APP_DIR / "services" / "logger.py"
TOOL_SERVICE = APP_DIR / "services" / "tool_service.py"


def _app_sources() -> list[Path]:
    return [p for p in APP_DIR.rglob("*.py") if p != LOGGER_MODULE]


def test_no_stdlib_getlogger_outside_logger_module():
    offenders = [
        str(p.relative_to(APP_DIR.parent))
        for p in _app_sources()
        if "logging.getLogger(" in p.read_text(encoding="utf-8")
    ]
    assert not offenders, f"stdlib logging.getLogger( found in: {offenders}"


def test_tool_service_has_no_print_calls():
    assert "print(" not in TOOL_SERVICE.read_text(encoding="utf-8")


def _close_handlers() -> None:
    root = logging.getLogger()
    for handler in root.handlers[:]:
        handler.close()
        root.removeHandler(handler)


def test_log_retention_removes_files_older_than_seven_days(tmp_path, monkeypatch):
    now = 1_900_000_000.0
    monkeypatch.setattr(logger_module, "time", SimpleNamespace(time=lambda: now), raising=False)
    expired = tmp_path / "debug.log.4"
    boundary = tmp_path / "operations.jsonl.2"
    recent = tmp_path / "debug.log.1"
    unrelated = tmp_path / "application.log.1"
    for path in (expired, boundary, recent, unrelated):
        path.write_text(path.name, encoding="utf-8")
    os.utime(expired, (now - (7 * 24 * 60 * 60) - 1, now - (7 * 24 * 60 * 60) - 1))
    os.utime(boundary, (now - (7 * 24 * 60 * 60), now - (7 * 24 * 60 * 60)))
    os.utime(recent, (now - 60, now - 60))
    os.utime(unrelated, (now - (30 * 24 * 60 * 60), now - (30 * 24 * 60 * 60)))

    try:
        logger_module.init_logging(log_dir=str(tmp_path))

        assert not expired.exists()
        assert boundary.exists()
        assert recent.exists()
        assert unrelated.exists()
    finally:
        _close_handlers()


def test_log_retention_caps_combined_debug_and_operations_data(tmp_path, monkeypatch):
    now = 1_900_000_000.0
    monkeypatch.setattr(logger_module, "time", SimpleNamespace(time=lambda: now), raising=False)
    monkeypatch.setattr(logger_module, "MAX_RETAINED_LOG_BYTES", 100, raising=False)
    oldest = tmp_path / "debug.log.3"
    middle = tmp_path / "operations.jsonl.1"
    newest = tmp_path / "debug.log.1"
    oldest.write_text("o" * 60, encoding="utf-8")
    middle.write_text("m" * 40, encoding="utf-8")
    newest.write_text("n" * 40, encoding="utf-8")
    os.utime(oldest, (now - 300, now - 300))
    os.utime(middle, (now - 200, now - 200))
    os.utime(newest, (now - 100, now - 100))

    try:
        logger_module.init_logging(log_dir=str(tmp_path))

        retained = [path for path in tmp_path.iterdir() if path.name != "operations.jsonl"]
        retained_bytes = sum(path.stat().st_size for path in retained if path.is_file())
        assert retained_bytes <= 100
        assert not oldest.exists()
        assert middle.exists()
        assert newest.exists()
    finally:
        _close_handlers()
