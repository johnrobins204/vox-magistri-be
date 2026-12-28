"""Shared helpers for the session tests (SPEC-0004). Plain module; no fixtures."""

import threading
import time
from copy import deepcopy
from queue import Full
from typing import Any

import pytest

from app.config import OllamaSettings, Settings
from app.services.inference_service import OllamaInferenceService
from app.services.messages import submit_user_message

# Configured local-development token used by authenticated test requests.
AUTH = {"Authorization": "Bearer dev"}


def make_stub_service(
    tool_service=None, species=None, world_store=None, **settings_kwargs
) -> OllamaInferenceService:
    """Real OllamaInferenceService built from a real Settings; constructing it connects to nothing."""
    settings = Settings(
        ollama=OllamaSettings(
            base_url="http://127.0.0.1:1",
            active_model="stub",
            timeout_seconds=1.0,
        ),
        llm_models={"models": {"stub": "Stub model"}},
        **settings_kwargs,
    )
    return OllamaInferenceService(
        settings, tool_service=tool_service, species=species, world_store=world_store
    )


def wait_idle(svc, timeout: float = 5.0) -> None:
    deadline = time.monotonic() + timeout
    while svc._queue.unfinished_tasks != 0:
        if time.monotonic() > deadline:
            pytest.fail("inference worker did not become idle")
        time.sleep(0.01)


def record_chat(svc, monkeypatch, *, reply_text: str | None = None) -> list[list[dict]]:
    calls: list[list[dict]] = []

    def chat(messages, **_kwargs):
        calls.append(deepcopy(messages))
        return reply_text if reply_text is not None else f"reply-{len(calls)}"

    monkeypatch.setattr(svc._client, "chat", chat)
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **_kw: iter([chat(messages)]))
    return calls


def capture_prompts(svc, monkeypatch, *, reply_text="again reply"):
    prompts = []

    def chat(messages, **_kwargs):
        prompts.append([(message["role"], message["content"]) for message in messages])
        return reply_text

    monkeypatch.setattr(svc._client, "chat", chat)
    monkeypatch.setattr(svc._client, "chat_stream", lambda messages, **_kw: iter([chat(messages)]))
    return prompts


def submit_turn(svc, store, content: str, *, session_id="s1"):
    message, created, queued = submit_user_message(
        store=store,
        inference=svc,
        session_id=session_id,
        payload={"content": content},
    )
    assert created
    assert queued
    wait_idle(svc)
    return message


class BlockingChat:
    def __init__(self, *, reply_text="gen", timeout=5.0):
        self.reply_text = reply_text
        self.timeout = timeout
        self.release = threading.Event()
        self.first_in = threading.Event()
        self.active = 0
        self.max_active = 0
        self._lock = threading.Lock()

    def __call__(self, _messages, **_kwargs):
        with self._lock:
            self.active += 1
            self.max_active = max(self.max_active, self.active)
        self.first_in.set()
        self.release.wait(self.timeout)
        with self._lock:
            self.active -= 1
        return self.reply_text


def add_completed_message(store, session_id, message_id, role, content) -> None:
    store.create_message(session_id, message_id, {"role": role, "content": content})
    store.update_message_status(session_id, message_id, "completed")


def without_updated_at(value):
    if isinstance(value, dict):
        return {key: without_updated_at(item) for key, item in value.items() if key != "updated_at"}
    if isinstance(value, list):
        return [without_updated_at(item) for item in value]
    return value


def queue_full_until_released(svc, monkeypatch):
    state = {"full": True}
    accept = svc._queue.put_nowait

    def put_nowait(job):
        if state["full"]:
            raise Full
        accept(job)

    monkeypatch.setattr(svc._queue, "put_nowait", put_nowait)
    return state


class FakeInference:
    """Inference stand-in. Never touches the store, so statuses never change."""

    def __init__(self, accept: bool = True):
        self.accept = accept
        self.calls: list[dict[str, Any]] = []
        self.model_loaded = True

    def enqueue(self, *, session_id, message_id, prompt, store) -> bool:
        self.calls.append(
            {
                "session_id": session_id,
                "message_id": message_id,
                "prompt": prompt,
                "store": store,
            }
        )
        return self.accept

    def queue_position(self, message_id) -> int:
        return 0

    def estimate_wait(self, message_id) -> float:
        return 0.0

    def cancel(self, message_id) -> bool:
        return True

    def validate_token(self, token) -> bool:
        return True

    async def shutdown(self) -> None:
        return None
