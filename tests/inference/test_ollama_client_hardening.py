"""Unit tests for OllamaSettings validation, client payloads, streaming, and reliability."""

from __future__ import annotations

import asyncio
import math

import httpx
import pytest

from app.config import OllamaSettings
from app.intelligence.client import IntelligenceError, OllamaClient
from app.intelligence.client.payloads import (
    extract_chat_content,
    extract_embedding,
    format_available_models,
    has_model,
)
from app.intelligence.client.runtime import _AsyncHttpRuntime
from app.intelligence.client.sync_stream import _END, _ERROR, _SyncStreamIterator
from app.intelligence.streaming import StreamProtocolError, decode_stream_payload

BASE_URL = "http://ollama.test:1"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"base_url": "   "},
        {"model": ""},
        {"timeout_seconds": 0},
        {"connect_timeout_seconds": -1},
        {"probe_timeout_seconds": 0},
        {"stream_timeout_seconds": 0},
        {"shutdown_timeout_seconds": 0},
    ],
)
def test_ollama_settings_rejects_invalid_values(kwargs):
    with pytest.raises(ValueError):
        OllamaSettings(**kwargs)


def test_ollama_settings_strips_url_and_model():
    cfg = OllamaSettings(base_url=" http://127.0.0.1:11434 ", model=" m1 ")
    assert cfg.base_url == "http://127.0.0.1:11434"
    assert cfg.model == "m1"


def test_format_available_models_edge_cases():
    assert format_available_models({"models": []}) == "none"
    assert format_available_models({"models": [{"model": "a"}, {"name": "b"}, {}, "skip"]}) == (
        "a, b, ?"
    )
    with pytest.raises(ValueError):
        format_available_models(["bad"])
    with pytest.raises(ValueError):
        format_available_models({"models": "bad"})


@pytest.mark.parametrize(
    ("payload", "target", "expected"),
    [
        ({"models": [{"model": "llama3.1:latest"}]}, "llama3.1", True),
        ({"models": [{"name": "llama3.1"}]}, "llama3.1:latest", True),
        ({"models": [{"model": "host:5000/m"}]}, "host:5000/m:latest", True),
        ({"models": [{"model": "llama3.1:8b"}]}, "llama3.1:latest", False),
        ({"models": ["skip", {"model": 123}]}, "llama3.1", False),
        ({"models": "bad"}, "llama3.1", False),
        ([], "llama3.1", False),
        ({"models": [{"model": "m1"}]}, "   ", False),
    ],
)
def test_has_model_tag_normalization(payload, target, expected):
    assert has_model(payload, target) is expected


@pytest.mark.parametrize(
    "payload",
    ["bad", {"message": "bad"}, {"message": {}}, {"message": {"content": 123}}, {"message": {"content": ""}}],
)
def test_extract_chat_content_rejects_invalid_payloads(payload):
    with pytest.raises(IntelligenceError):
        extract_chat_content(payload)


def test_extract_embedding_validates_strict_embed_shape():
    assert extract_embedding({"embeddings": [[1, 2.5]]}) == [1.0, 2.5]
    for bad in (
        "bad",
        {"embedding": [0.1, 0.2]},  # legacy /api/embeddings key dropped
        {"embeddings": []},
        {"embeddings": [[]]},
        {"embeddings": [[True, 1.0]]},
        {"embeddings": [[math.nan]]},
        {"embeddings": [[math.inf]]},
    ):
        with pytest.raises(IntelligenceError):
            extract_embedding(bad)


def test_streaming_decoder_surfaces_error_and_final_token():
    with pytest.raises(StreamProtocolError, match="model crashed"):
        decode_stream_payload("", '{"error":"model crashed"}')
    with pytest.raises(StreamProtocolError, match="unknown error"):
        decode_stream_payload("", '{"error":"   "}')
    with pytest.raises(StreamProtocolError, match="boom"):
        decode_stream_payload("", '{"error":"boom","done":true}')

    final = decode_stream_payload("", '{"message":{"content":"tail"},"done":true}')
    assert final.tokens == ("tail",)
    assert final.done is True
    assert decode_stream_payload("", '{"done":true}').tokens == ()


class _HardeningStreamResponse:
    def __init__(self, lines=(), *, status_code=200, sleep_seconds=0.0, body=b""):
        self.lines = lines
        self.status_code = status_code
        self.sleep_seconds = sleep_seconds
        self._body = body
        self._read = False
        self.closed = False

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        self.closed = True

    def raise_for_status(self):
        if self.status_code >= 400:
            req = httpx.Request("POST", f"{BASE_URL}/api/chat")
            raise httpx.HTTPStatusError(
                "status",
                request=req,
                response=httpx.Response(self.status_code, content=self._body, request=req),
            )

    async def aiter_lines(self):
        for line in self.lines:
            yield line
        if self.sleep_seconds:
            await asyncio.sleep(self.sleep_seconds)


class _HardeningPool:
    def __init__(self, **kwargs):
        self.post_reply = httpx.Response(
            200, json={"embeddings": [[0.5]]}, request=httpx.Request("POST", BASE_URL)
        )
        self.get_reply = httpx.Response(
            200, json={"models": [{"model": "other"}]}, request=httpx.Request("GET", BASE_URL)
        )
        self.streams: list[_HardeningStreamResponse] = []
        self.gets: list[str] = []
        self.close_count = 0
        self.close_sleep = 0.0

    async def post(self, url, **kwargs):
        return self.post_reply

    async def get(self, url, **kwargs):
        self.gets.append(url)
        return self.get_reply

    def stream(self, method, url, **kwargs):
        return self.streams.pop(0)

    async def aclose(self):
        if self.close_sleep:
            await asyncio.sleep(self.close_sleep)
        self.close_count += 1


def _install_pool(monkeypatch) -> list[_HardeningPool]:
    instances: list[_HardeningPool] = []

    def factory(**kwargs):
        pool = _HardeningPool(**kwargs)
        instances.append(pool)
        return pool

    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", factory)
    return instances


def test_constructor_and_runtime_reject_bad_args(monkeypatch):
    with pytest.raises(ValueError):
        OllamaClient("   ", "m1")
    with pytest.raises(ValueError):
        OllamaClient(BASE_URL, "   ")
    with pytest.raises(ValueError):
        OllamaClient(BASE_URL, "m1", 0)
    with pytest.raises(ValueError):
        _AsyncHttpRuntime(0)

    def broken(**kwargs):
        raise RuntimeError("boom startup")

    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", broken)
    with pytest.raises(RuntimeError, match="boom startup"):
        _AsyncHttpRuntime(1.0)


def test_closed_client_and_context_manager(monkeypatch):
    instances = _install_pool(monkeypatch)
    with OllamaClient(BASE_URL, "m1", 2.0) as client:
        pass
    assert instances[0].close_count == 1
    with pytest.raises(IntelligenceError, match="closed"):
        client.chat([{"role": "user", "content": "hi"}])
    with pytest.raises(IntelligenceError, match="closed"):
        client.embed("hi")
    with pytest.raises(IntelligenceError, match="closed"):
        client.chat_stream([{"role": "user", "content": "hi"}])
    assert client.probe_health() is False


def test_404_and_500_diagnostics_across_embed_and_stream(monkeypatch):
    instances = _install_pool(monkeypatch)
    with OllamaClient(BASE_URL, "m1", 2.0) as client:
        pool = instances[0]
        req = httpx.Request("POST", f"{BASE_URL}/api/embed")
        pool.post_reply = httpx.Response(404, text="missing", request=req)
        with pytest.raises(IntelligenceError, match="model 'm1' not found.*other"):
            client.embed("hi")

        pool.post_reply = httpx.Response(500, text="embed boom", request=req)
        with pytest.raises(IntelligenceError, match="embed boom"):
            client.embed("hi")

        pool.streams.append(_HardeningStreamResponse(status_code=404))
        with pytest.raises(IntelligenceError, match="model 'm1' not found.*other"):
            list(client.chat_stream([{"role": "user", "content": "hi"}]))

        pool.streams.append(_HardeningStreamResponse(status_code=500, body=b"stream boom"))
        with pytest.raises(IntelligenceError, match="stream boom"):
            list(client.chat_stream([{"role": "user", "content": "hi"}]))

        assert pool.gets == [f"{BASE_URL}/api/tags", f"{BASE_URL}/api/tags"]


def test_stream_eof_timeout_error_and_context_manager(monkeypatch):
    instances = _install_pool(monkeypatch)
    with OllamaClient(BASE_URL, "m1", 2.0, stream_timeout_seconds=0.05) as client:
        pool = instances[0]

        pool.streams.append(_HardeningStreamResponse(['{"message":{"content":"partial"}}']))
        with pytest.raises(IntelligenceError, match="ended before completion"):
            list(client.chat_stream([{"role": "user", "content": "hi"}]))

        pool.streams.append(_HardeningStreamResponse(['{"error":"oom"}']))
        with pytest.raises(IntelligenceError, match="oom"):
            list(client.chat_stream([{"role": "user", "content": "hi"}]))

        hanging = _HardeningStreamResponse(sleep_seconds=1.0)
        pool.streams.append(hanging)
        with pytest.raises(IntelligenceError, match="timed out"):
            list(client.chat_stream([{"role": "user", "content": "hi"}]))
        assert hanging.closed

        early = _HardeningStreamResponse(['{"message":{"content":"first"}}'], sleep_seconds=1.0)
        pool.streams.append(early)
        with client.chat_stream([{"role": "user", "content": "hi"}]) as stream:
            assert next(stream) == "first"
        assert early.closed


def test_sync_stream_unknown_error_and_runtime_close_timeout(monkeypatch):
    runtime = _AsyncHttpRuntime(1.0, shutdown_timeout_seconds=0.05)
    try:
        async def bad_stream(output, started, complete):
            started.set()
            output.put((_ERROR, "non-exception"))
            output.put((_END, None))
            complete.set()

        iterator = _SyncStreamIterator(runtime.submit, bad_stream, close_wait_seconds=0.2)
        with pytest.raises(IntelligenceError, match="unknown stream error"):
            next(iterator)
        with pytest.raises(StopIteration):
            next(iterator)
        iterator.close()
        iterator.close()
    finally:
        runtime.close()

    instances = _install_pool(monkeypatch)
    hanging_rt = _AsyncHttpRuntime(1.0, shutdown_timeout_seconds=0.05)
    instances[0].close_sleep = 0.5
    hanging_rt.submit(lambda: asyncio.sleep(5.0))
    hanging_rt.close()
