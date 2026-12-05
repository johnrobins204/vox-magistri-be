from contextlib import contextmanager

import httpx
import pytest

from app.intelligence.client import IntelligenceError, OllamaClient

BASE_URL = "http://ollama.test:1"


class FakeStreamResponse:
    def __init__(self, lines=(), error=None, status_code=200):
        self.lines = lines
        self.error = error
        self.status_code = status_code
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.closed = True

    def raise_for_status(self):
        if self.status_code >= 400:
            request = httpx.Request("POST", f"{BASE_URL}/api/chat")
            raise httpx.HTTPStatusError(
                "status",
                request=request,
                response=httpx.Response(self.status_code, request=request),
            )

    def iter_lines(self):
        if self.error is not None:
            raise self.error
        yield from self.lines


class FakeClient:
    instances = []

    def __init__(self, *, timeout):
        self.timeout = timeout
        self.request = None
        self.response = None
        self.closed = False
        FakeClient.instances.append(self)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.closed = True

    def stream(self, method, url, *, json, timeout):
        self.request = (method, url, json, timeout)
        return self.response


@pytest.fixture
def streamed(monkeypatch):
    FakeClient.instances = []

    def factory(*, timeout):
        client = FakeClient(timeout=timeout)
        return client

    monkeypatch.setattr("app.intelligence.client.httpx.Client", factory)
    return FakeClient.instances


def test_chat_stream_ndjson_chunk_boundaries(streamed):
    response = FakeStreamResponse(
        [
            '{"message":{"content":"Hel',
            'lo"}}',
            '{"message":{"content":" world"},"done":false}',
            '{"done":true}',
        ]
    )

    def factory(*, timeout):
        client = FakeClient(timeout=timeout)
        client.response = response
        return client

    import app.intelligence.client as client_module

    client_module.httpx.Client = factory
    iterator = OllamaClient(BASE_URL, "m1", 7.0).chat_stream([{"role": "user", "content": "hi"}])

    assert list(iterator) == ["Hello", " world"]
    assert response.closed
    assert client_module.httpx  # exercise module wiring


def test_chat_stream_keeps_httpx_context_manager_alive(streamed):
    class GuardedResponse(FakeStreamResponse):
        def iter_lines(self):
            if self.closed:
                raise httpx.StreamClosed(
                    "Attempted to read or stream content, but the stream has been closed."
                )
            yield from super().iter_lines()

    class ResponseContext:
        def __init__(self, response):
            self.response = response

        @contextmanager
        def open(self):
            try:
                yield self.response
            finally:
                self.response.closed = True

    response = GuardedResponse(
        [
            '{"message":{"content":"Hello"},"done":false}',
            '{"done":true}',
        ]
    )

    client = FakeClient(timeout=7.0)
    client.stream = lambda *args, **kwargs: ResponseContext(response).open()
    streamed.append(client)

    import app.intelligence.client as client_module

    client_module.httpx.Client = lambda *, timeout: client
    assert list(
        OllamaClient(BASE_URL, "m1", 7.0).chat_stream([{"role": "user", "content": "hi"}])
    ) == ["Hello"]
    assert response.closed
    assert client.closed


def test_chat_stream_close_closes_response(streamed):
    response = FakeStreamResponse(["", '{"message":{"content":"partial"},"done":false}'])
    client = FakeClient(timeout=7.0)
    client.response = response
    streamed.append(client)

    import app.intelligence.client as client_module

    client_module.httpx.Client = lambda *, timeout: client
    iterator = OllamaClient(BASE_URL, "m1", 7.0).chat_stream([{"role": "user", "content": "hi"}])
    assert next(iterator) == "partial"
    iterator.close()
    assert response.closed
    assert client.closed


def test_chat_stream_failure_maps_to_intelligence_error(streamed):
    response = FakeStreamResponse(error=httpx.ConnectError("dropped"))

    import app.intelligence.client as client_module

    client_module.httpx.Client = lambda *, timeout: type(
        "C",
        (),
        {
            "__enter__": lambda self: self,
            "__exit__": lambda self, *args: setattr(self, "closed", True),
            "stream": lambda self, *args, **kwargs: response,
        },
    )()

    with pytest.raises(IntelligenceError):
        list(OllamaClient(BASE_URL, "m1", 7.0).chat_stream([{"role": "user", "content": "hi"}]))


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
def test_chat_stream_invalid_chunks_map_to_intelligence_error(streamed, line):
    response = FakeStreamResponse([line])

    import app.intelligence.client as client_module

    client_module.httpx.Client = lambda *, timeout: type(
        "C",
        (),
        {
            "__enter__": lambda self: self,
            "__exit__": lambda self, *args: setattr(self, "closed", True),
            "stream": lambda self, *args, **kwargs: response,
        },
    )()

    with pytest.raises(IntelligenceError):
        list(OllamaClient(BASE_URL, "m1", 7.0).chat_stream([{"role": "user", "content": "hi"}]))


@pytest.mark.parametrize(
    ("payload", "model", "healthy"),
    [
        ({"models": [{"model": "m1"}]}, "m1", True),
        ({"models": [{"name": "m1"}]}, "m1", True),
        ({"models": [{"model": "other"}]}, "m1", False),
        ({"unexpected": []}, "m1", False),
    ],
)
def test_probe_health_model_availability(monkeypatch, payload, model, healthy):
    response = httpx.Response(
        200,
        json=payload,
        request=httpx.Request("GET", f"{BASE_URL}/api/tags"),
    )
    monkeypatch.setattr("app.intelligence.client.httpx.get", lambda *args, **kwargs: response)

    assert OllamaClient(BASE_URL, model, 7.0).probe_health() is healthy


@pytest.mark.parametrize(
    "error",
    [
        httpx.TimeoutException("timeout"),
        httpx.ConnectError("unreachable"),
        ValueError("bad payload"),
    ],
)
def test_probe_health_failures(monkeypatch, error):
    def fail(*args, **kwargs):
        raise error

    monkeypatch.setattr("app.intelligence.client.httpx.get", fail)
    assert OllamaClient(BASE_URL, "m1", 7.0).probe_health() is False
