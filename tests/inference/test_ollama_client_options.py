"""Unit tests for ModelOptions, ChatRequestOptions, and wire serialization."""

from __future__ import annotations

import httpx
import pytest

from app.intelligence.client import ChatRequestOptions, ModelOptions, OllamaClient

BASE_URL = "http://ollama.test:1"


def test_model_options_to_payload_omits_none():
    assert ModelOptions().to_payload() == {}
    opts = ModelOptions(
        temperature=0.2,
        top_p=0.9,
        top_k=40,
        min_p=0.05,
        num_ctx=8192,
        num_predict=256,
        seed=42,
        repeat_penalty=1.1,
        stop=("END",),
    )
    assert opts.to_payload() == {
        "temperature": 0.2,
        "top_p": 0.9,
        "top_k": 40,
        "min_p": 0.05,
        "num_ctx": 8192,
        "num_predict": 256,
        "seed": 42,
        "repeat_penalty": 1.1,
        "stop": ["END"],
    }


@pytest.mark.parametrize(
    "kwargs",
    [
        {"temperature": -0.1},
        {"top_p": 1.1},
        {"top_k": -1},
        {"min_p": -0.1},
        {"num_ctx": 0},
        {"num_predict": -3},
        {"repeat_penalty": -0.1},
    ],
)
def test_model_options_validation(kwargs):
    with pytest.raises(ValueError):
        ModelOptions(**kwargs)


def test_chat_request_options_to_payload():
    assert ChatRequestOptions().to_payload() == {}
    assert ChatRequestOptions(options=ModelOptions()).to_payload() == {}
    req_opts = ChatRequestOptions(
        options=ModelOptions(temperature=0.0, num_ctx=4096),
        format="json",
        keep_alive="10m",
        think=False,
    )
    assert req_opts.to_payload() == {
        "options": {"temperature": 0.0, "num_ctx": 4096},
        "format": "json",
        "keep_alive": "10m",
        "think": False,
    }


def test_client_forwards_request_options_on_chat_generate_and_stream(monkeypatch):
    posts: list[dict] = []
    streams: list[dict] = []

    class _FakeStream:
        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            pass

        def raise_for_status(self):
            pass

        async def aiter_lines(self):
            yield '{"message":{"content":"ok"},"done":true}'

    class _FakePool:
        def __init__(self, **kwargs):
            pass

        async def post(self, url, **kwargs):
            posts.append(kwargs["json"])
            return httpx.Response(
                200,
                json={"message": {"content": "pong"}},
                request=httpx.Request("POST", url),
            )

        def stream(self, method, url, **kwargs):
            streams.append(kwargs["json"])
            return _FakeStream()

        async def aclose(self):
            pass

    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", _FakePool)
    opts = ChatRequestOptions(
        options=ModelOptions(num_ctx=8192, seed=7),
        format={"type": "object", "properties": {"ok": {"type": "boolean"}}},
        keep_alive=0,
        think="low",
    )
    with OllamaClient(BASE_URL, "m1", 5.0) as client:
        assert client.chat([{"role": "user", "content": "hi"}], request_options=opts) == "pong"
        assert client.generate("hi", request_options=opts) == "pong"
        assert list(client.chat_stream([{"role": "user", "content": "hi"}], request_options=opts)) == ["ok"]

    expected = opts.to_payload()
    assert len(posts) == 2
    for body in posts:
        for key, value in expected.items():
            assert body[key] == value
    assert len(streams) == 1
    for key, value in expected.items():
        assert streams[0][key] == value
