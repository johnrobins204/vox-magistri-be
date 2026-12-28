"""OllamaClient sync façades and pooled transport lifecycle."""

import httpx
import pytest

from app.intelligence.client import IntelligenceClient, IntelligenceError, OllamaClient

BASE_URL = "http://ollama.test:1"
CHAT_URL = f"{BASE_URL}/api/chat"


def _response(status: int, payload=None, text: str = "", method: str = "POST") -> httpx.Response:
    request = httpx.Request(method, CHAT_URL)
    if payload is not None:
        return httpx.Response(status, json=payload, request=request)
    return httpx.Response(status, text=text, request=request)


class _FakeAsyncClient:
    instances = []

    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.posts: list[dict] = []
        self.gets: list[str] = []
        self.reply: httpx.Response | None = None
        self.error: Exception | None = None
        self.close_count = 0
        self.__class__.instances.append(self)

    async def post(self, url, **kwargs):
        self.posts.append({"url": url, **kwargs})
        if self.error is not None:
            raise self.error
        return self.reply

    async def get(self, url, **kwargs):
        self.gets.append(url)
        if self.error is not None:
            raise self.error
        return _response(
            200,
            payload={"models": [{"model": "m1"}]},
            method="GET",
        )

    async def aclose(self):
        self.close_count += 1


@pytest.fixture
def fake_async_client(monkeypatch):
    _FakeAsyncClient.instances = []
    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", _FakeAsyncClient)
    yield _FakeAsyncClient
    for instance in _FakeAsyncClient.instances:
        if instance.close_count == 0:
            # A real OllamaClient owns this close; cleanup only protects a failed assertion.
            instance.close_count = -1


@pytest.fixture
def client(fake_async_client):
    client = OllamaClient(BASE_URL, "m1", 7.0)
    yield client
    client.close()


@pytest.fixture
def transport(fake_async_client):
    client = OllamaClient(BASE_URL, "m1", 7.0)
    yield client, fake_async_client.instances[0]
    client.close()


def test_repeated_sync_facades_reuse_one_pooled_async_client(transport):
    client, pool = transport
    pool.reply = _response(200, payload={"message": {"content": "pong"}})

    assert client.chat([{"role": "user", "content": "one"}]) == "pong"
    assert client.generate("two") == "pong"

    assert len(_FakeAsyncClient.instances) == 1
    assert [post["url"] for post in pool.posts] == [CHAT_URL, CHAT_URL]


def test_chat_sends_list_verbatim(transport):
    client, pool = transport
    msgs = [
        {"role": "system", "content": "S"},
        {"role": "user", "content": "u"},
        {"role": "assistant", "content": "a"},
    ]
    pool.reply = _response(200, payload={"message": {"content": "pong"}})

    assert client.chat(msgs) == "pong"

    assert pool.posts == [
        {
            "url": CHAT_URL,
            "json": {"model": "m1", "messages": msgs, "stream": False, "think": False},
            "timeout": httpx.Timeout(7.0, connect=5.0),
        }
    ]


def test_chat_model_override(transport):
    client, pool = transport
    pool.reply = _response(200, payload={"message": {"content": "pong"}})

    client.chat([{"role": "user", "content": "x"}], model="m2")

    assert pool.posts[0]["json"]["model"] == "m2"


def test_generate_posts_single_user_message(transport):
    client, pool = transport
    pool.reply = _response(200, payload={"message": {"content": "pong"}})

    assert client.generate("hi") == "pong"
    assert pool.posts[0]["json"]["messages"] == [{"role": "user", "content": "hi"}]


def test_generate_model_override_is_posted(transport):
    client, pool = transport
    pool.reply = _response(200, payload={"message": {"content": "pong"}})

    client.generate("hi", model="m2")

    assert pool.posts[0]["json"]["model"] == "m2"


def test_generate_delegates_to_chat_once(client, monkeypatch):
    seen: list[tuple[tuple, dict]] = []

    def fake_chat(*args, **kwargs):
        seen.append((args, kwargs))
        return "delegated"

    monkeypatch.setattr(client, "chat", fake_chat)

    assert client.generate("hi", model="m2") == "delegated"
    assert seen == [(([{"role": "user", "content": "hi"}],), {"model": "m2"})]


def test_chat_404_maps_to_model_not_found(transport):
    client, pool = transport
    pool.reply = _response(404, text="no such model")

    with pytest.raises(IntelligenceError) as excinfo:
        client.chat([{"role": "user", "content": "x"}])

    assert "model 'm1' not found" in str(excinfo.value)
    assert pool.gets == [f"{BASE_URL}/api/tags"]


def test_chat_500_maps_with_body_text(transport):
    client, pool = transport
    pool.reply = _response(500, text="kaboom from server")

    with pytest.raises(IntelligenceError) as excinfo:
        client.chat([{"role": "user", "content": "x"}])

    assert "kaboom from server" in str(excinfo.value)


def test_chat_transport_error_maps_to_intelligence_error(transport):
    client, pool = transport
    pool.error = httpx.ConnectError("connection refused")

    with pytest.raises(IntelligenceError):
        client.chat([{"role": "user", "content": "x"}])


def test_chat_empty_content_maps_to_intelligence_error(transport):
    client, pool = transport
    pool.reply = _response(200, payload={"message": {"content": ""}})

    with pytest.raises(IntelligenceError) as excinfo:
        client.chat([{"role": "user", "content": "x"}])

    assert "empty response" in str(excinfo.value)


def test_close_is_idempotent_and_does_not_reopen_pool(fake_async_client):
    client = OllamaClient(BASE_URL, "m1", 7.0)
    pool = fake_async_client.instances[0]

    client.close()
    client.close()

    assert pool.close_count == 1
    assert len(fake_async_client.instances) == 1
    with pytest.raises(IntelligenceError, match="closed"):
        client.chat([{"role": "user", "content": "later"}])
    assert len(pool.posts) == 0
    assert len(fake_async_client.instances) == 1


def test_protocol_declares_sync_facades_and_close():
    assert hasattr(IntelligenceClient, "chat")
    assert hasattr(IntelligenceClient, "generate")
    assert hasattr(IntelligenceClient, "close")


def test_ollama_client_has_chat_generate_and_close():
    assert callable(OllamaClient.chat)
    assert callable(OllamaClient.generate)
    assert callable(OllamaClient.close)
