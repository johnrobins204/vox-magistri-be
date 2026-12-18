import asyncio
import threading

import httpx
import pytest

from app.intelligence.client import IntelligenceError, OllamaClient

BASE_URL = "http://ollama.test:1"


class FakeStreamResponse:
    def __init__(self, lines=(), error=None, status_code=200, block_after=False):
        self.lines = lines
        self.error = error
        self.status_code = status_code
        self.block_after = block_after
        self.closed = False
        self.entered = threading.Event()
        self.blocked = asyncio.Event()

    async def __aenter__(self):
        self.entered.set()
        return self

    async def __aexit__(self, *args):
        self.closed = True

    def raise_for_status(self):
        if self.status_code >= 400:
            request = httpx.Request("POST", f"{BASE_URL}/api/chat")
            raise httpx.HTTPStatusError(
                "status",
                request=request,
                response=httpx.Response(self.status_code, request=request),
            )

    async def aread(self):
        return b""

    async def aiter_lines(self):
        if self.error is not None:
            raise self.error
        for line in self.lines:
            yield line
        if self.block_after:
            await self.blocked.wait()

    @property
    def text(self):
        return ""


class FakeAsyncClient:
    instances = []

    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.responses = []
        self.requests = []
        self.get_payload = {"models": [{"model": "m1"}]}
        self.get_error = None
        self.close_count = 0
        self.__class__.instances.append(self)

    def stream(self, method, url, **kwargs):
        self.requests.append((method, url, kwargs))
        return self.responses.pop(0)

    async def post(self, url, **kwargs):
        self.requests.append(("POST", url, kwargs))
        payload = (
            {"message": {"content": "chat"}}
            if url.endswith("/api/chat")
            else {"embeddings": [[0.25, 0.75]]}
        )
        return httpx.Response(200, json=payload, request=httpx.Request("POST", url))

    async def get(self, url, **kwargs):
        if self.get_error is not None:
            raise self.get_error
        return httpx.Response(
            200,
            json=self.get_payload,
            request=httpx.Request("GET", url),
        )

    async def aclose(self):
        self.close_count += 1


@pytest.fixture
def pool(monkeypatch):
    FakeAsyncClient.instances = []
    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", FakeAsyncClient)
    client = OllamaClient(BASE_URL, "m1", 7.0)
    yield client, FakeAsyncClient.instances[0]
    client.close()


def test_chat_stream_ndjson_chunk_boundaries_and_pool_reuse(pool):
    client, async_client = pool
    first = FakeStreamResponse(
        [
            '{"message":{"content":"Hel',
            'lo"}}',
            '{"message":{"content":" world"},"done":false}',
            '{"done":true}',
        ]
    )
    second = FakeStreamResponse(
        [
            '{"message":{"content":"again"},"done":false}',
            '{"done":true}',
        ]
    )
    async_client.responses.extend([first, second])

    assert list(client.chat_stream([{"role": "user", "content": "hi"}])) == [
        "Hello",
        " world",
    ]
    assert list(client.chat_stream([{"role": "user", "content": "again"}])) == ["again"]

    assert first.closed
    assert second.closed
    assert len(FakeAsyncClient.instances) == 1
    assert [request[:2] for request in async_client.requests] == [
        ("POST", f"{BASE_URL}/api/chat"),
        ("POST", f"{BASE_URL}/api/chat"),
    ]


def test_all_ollama_operations_reuse_one_pooled_async_client(pool):
    client, async_client = pool
    async_client.responses.append(
        FakeStreamResponse(
            [
                '{"message":{"content":"stream"},"done":false}',
                '{"done":true}',
            ]
        )
    )

    assert client.chat([{"role": "user", "content": "chat"}]) == "chat"
    assert client.embed("embed") == [0.25, 0.75]
    assert list(client.chat_stream([{"role": "user", "content": "stream"}])) == ["stream"]
    assert client.probe_health() is True

    assert len(FakeAsyncClient.instances) == 1
    assert [request[1] for request in async_client.requests] == [
        f"{BASE_URL}/api/chat",
        f"{BASE_URL}/api/embed",
        f"{BASE_URL}/api/chat",
    ]


def test_chat_stream_close_cancels_and_closes_response(pool):
    client, async_client = pool
    response = FakeStreamResponse(
        ['{"message":{"content":"partial"},"done":false}'],
        block_after=True,
    )
    async_client.responses.append(response)

    iterator = client.chat_stream([{"role": "user", "content": "hi"}])
    assert next(iterator) == "partial"
    iterator.close()

    assert response.closed
    assert async_client.close_count == 0


def test_chat_stream_close_before_consumption_closes_response(pool):
    client, async_client = pool
    response = FakeStreamResponse(block_after=True)
    async_client.responses.append(response)
    iterator = client.chat_stream([{"role": "user", "content": "hi"}])

    assert response.entered.wait(1.0)
    iterator.close()
    assert list(iterator) == []

    assert response.closed


def test_chat_stream_failure_maps_to_intelligence_error(pool):
    client, async_client = pool
    async_client.responses.append(FakeStreamResponse(error=httpx.ConnectError("dropped")))

    with pytest.raises(IntelligenceError, match="dropped"):
        list(client.chat_stream([{"role": "user", "content": "hi"}]))


@pytest.mark.parametrize(
    "line",
    [
        '{"done":false}',
        '{"message":{},"done":false}',
        '{"message":{"content":42},"done":false}',
        "not-json",
        "[1,2,3]",
    ],
)
def test_chat_stream_invalid_chunks_map_to_intelligence_error(pool, line):
    client, async_client = pool
    async_client.responses.append(FakeStreamResponse([line]))

    with pytest.raises(IntelligenceError):
        list(client.chat_stream([{"role": "user", "content": "hi"}]))


@pytest.mark.parametrize(
    ("payload", "model", "healthy"),
    [
        ({"models": [{"model": "m1"}]}, "m1", True),
        ({"models": [{"name": "m1"}]}, "m1", True),
        ({"models": [{"model": "other"}]}, "m1", False),
        ({"unexpected": []}, "m1", False),
    ],
)
def test_probe_health_model_availability(pool, payload, model, healthy):
    client, async_client = pool
    async_client.get_payload = payload
    assert client.probe_health() is healthy


@pytest.mark.parametrize(
    "error",
    [
        httpx.TimeoutException("timeout"),
        httpx.ConnectError("unreachable"),
        ValueError("bad payload"),
    ],
)
def test_probe_health_failures(pool, error):
    client, async_client = pool
    async_client.get_error = error
    assert client.probe_health() is False
