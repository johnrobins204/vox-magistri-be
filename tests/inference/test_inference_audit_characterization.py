"""SPEC-0067 WP-5 inference-path characterization and complexity regressions."""

from __future__ import annotations

import ast
import asyncio
import subprocess
import sys
from pathlib import Path

import pytest

from app.repos import SqliteSessionStore
from app.services.inference_service import InferenceEventKind
from tests.fixtures.session_helpers import make_stub_service, wait_idle

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "app"


class RecordingStore(SqliteSessionStore):
    def __init__(self) -> None:
        super().__init__(":memory:")
        self.transitions: list[tuple[str, dict | None]] = []
        self.reply_commits: list[tuple[str, str, str]] = []

    def update_message_status(
        self, session_id: str, message_id: str, status: str, meta: dict | None = None
    ) -> None:
        if message_id == "u1":
            self.transitions.append((status, meta))
        super().update_message_status(session_id, message_id, status, meta=meta)

    def commit_inference_reply(
        self,
        session_id: str,
        user_message_id: str,
        content: str,
        *,
        meta: dict[str, object] | None = None,
        reply_id: str | None = None,
    ) -> dict:
        reply = super().commit_inference_reply(
            session_id,
            user_message_id,
            content,
            meta=meta,
            reply_id=reply_id,
        )
        source = self.get_message(session_id, user_message_id)
        assert source is not None
        self.reply_commits.append((reply["id"], reply["status"], source["status"]))
        return reply


@pytest.fixture
def inference_env():
    service = make_stub_service()
    store = RecordingStore()
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"})
    yield service, store
    asyncio.run(service.shutdown())
    store.close()


def _parse(relative_path: str) -> ast.Module:
    return ast.parse((APP / relative_path).read_text(encoding="utf-8"))


def test_inference_queue_stream_completion_and_error_contract_is_stable(
    inference_env, monkeypatch
) -> None:
    service, store = inference_env
    calls: list[list[dict[str, str]]] = []

    def stream(messages: list[dict[str, str]], **_: object):
        calls.append(messages)
        yield "Hello"
        yield " world"

    monkeypatch.setattr(service._client, "chat_stream", stream)
    subscriber = service.subscribe("u1")

    assert service.enqueue(session_id="s1", message_id="u1", prompt="hello", store=store)
    wait_idle(service)

    events = subscriber.drain()
    assert [event.kind for event in events] == [
        InferenceEventKind.TOKEN,
        InferenceEventKind.TOKEN,
        InferenceEventKind.DONE,
    ]
    assert len(calls) == 1
    assert calls[0][-1] == {"role": "user", "content": "hello"}
    assert [status for status, _ in store.transitions] == ["queued", "running"]
    messages = store.list_messages("s1")
    assert messages[-1]["content"] == "Hello world"
    assert store.reply_commits == [(messages[-1]["id"], "completed", "completed")]
    assert events[-1].reply_id == messages[-1]["id"]

    store.create_message("s1", "u2", {"role": "user", "content": "again"})
    failed_subscriber = service.subscribe("u2")

    def broken(*_: object, **__: object):
        raise RuntimeError("stream down")

    monkeypatch.setattr(service._client, "chat_stream", broken)
    assert service.enqueue(session_id="s1", message_id="u2", prompt="again", store=store)
    wait_idle(service)

    assert [event.kind for event in failed_subscriber.drain()] == [InferenceEventKind.ERROR]
    failed = store.get_message("s1", "u2")
    assert failed["status"] == "error"
    assert failed["meta"]["error"] == "workflow step failed"
    assert len(store.list_messages("s1")) == 3


def test_inference_extraction_boundaries_keep_transport_and_helpers_pure() -> None:
    from app.intelligence import streaming
    from app.services import inference_lifecycle

    for module in (streaming, inference_lifecycle):
        tree = ast.parse(Path(module.__file__).read_text(encoding="utf-8"))
        imports = {
            node.module
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module is not None
        }
        names = {
            alias.name
            for node in ast.walk(tree)
            if isinstance(node, ast.Import)
            for alias in node.names
        }
        assert not any(name == "httpx" or name.startswith("app.repos") for name in imports | names)
        assert not any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id in {"store", "client", "service"}
            for node in ast.walk(tree)
        )

    service_source = _parse("services/inference_service.py")
    worker = next(
        node
        for node in ast.walk(service_source)
        if isinstance(node, ast.FunctionDef) and node.name == "_worker_loop"
    )
    assert not any(
        isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == "self"
        and node.attr == "_client"
        for node in ast.walk(worker)
    )
    assert "decode_stream_payload" in vars(streaming)
    assert "classify_job_dispatch" in vars(inference_lifecycle)


def test_confirmed_inference_hotspots_are_below_complexity_ceiling() -> None:
    ruff = Path(sys.executable).with_name("ruff")
    completed = subprocess.run(
        [
            str(ruff),
            "check",
            "app/services/inference_service.py",
            "app/services/inference_lifecycle.py",
            "app/intelligence/client.py",
            "app/intelligence/streaming.py",
            "--select",
            "C901",
            "--output-format",
            "concise",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
