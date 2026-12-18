"""Unit tests for ChatResponse, ChatResponseMetadata, and chat_with_metadata."""

from __future__ import annotations

import httpx

from app.intelligence.client import (
    ChatResponse,
    ChatResponseMetadata,
    OllamaClient,
)
from app.intelligence.client.payloads import extract_chat_metadata, extract_chat_response

BASE_URL = "http://ollama.test:1"


def test_extract_chat_metadata_and_response():
    payload = {
        "model": "m1",
        "created_at": "2026-12-18T21:00:00Z",
        "message": {"role": "assistant", "content": "pong"},
        "done": True,
        "done_reason": "stop",
        "total_duration": 1000,
        "load_duration": 200,
        "prompt_eval_count": 12,
        "prompt_eval_duration": 300,
        "eval_count": 4,
        "eval_duration": 500,
    }
    resp = extract_chat_response(payload)
    assert resp == ChatResponse(
        content="pong",
        metadata=ChatResponseMetadata(
            model="m1",
            created_at="2026-12-18T21:00:00Z",
            done=True,
            done_reason="stop",
            total_duration_ns=1000,
            load_duration_ns=200,
            prompt_eval_count=12,
            prompt_eval_duration_ns=300,
            eval_count=4,
            eval_duration_ns=500,
        ),
    )


def test_extract_chat_metadata_tolerates_missing_or_wrong_types():
    assert extract_chat_metadata("not-a-dict") == ChatResponseMetadata()
    meta = extract_chat_metadata(
        {"done": "yes", "eval_count": True, "total_duration": "100", "model": 123}
    )
    assert meta == ChatResponseMetadata()


def test_client_chat_with_metadata_preserves_chat_string_api(monkeypatch):
    payload = {
        "model": "m1",
        "message": {"role": "assistant", "content": "hello"},
        "done": True,
        "done_reason": "length",
        "prompt_eval_count": 20,
        "eval_count": 50,
        "eval_duration": 900,
    }

    class _FakePool:
        def __init__(self, **kwargs):
            pass

        async def post(self, url, **kwargs):
            return httpx.Response(200, json=payload, request=httpx.Request("POST", url))

        async def aclose(self):
            pass

    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", _FakePool)
    with OllamaClient(BASE_URL, "m1", 5.0) as client:
        full = client.chat_with_metadata([{"role": "user", "content": "hi"}])
        plain = client.chat([{"role": "user", "content": "hi"}])

    assert full.content == "hello"
    assert full.metadata.done_reason == "length"
    assert full.metadata.prompt_eval_count == 20
    assert full.metadata.eval_count == 50
    assert full.metadata.eval_duration_ns == 900
    assert plain == "hello"
