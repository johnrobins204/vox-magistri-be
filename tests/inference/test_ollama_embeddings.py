import httpx
import pytest

from app.config import OllamaSettings
from app.intelligence.client import IntelligenceError, OllamaClient
from app.services.inference_service import OllamaInferenceService


def test_optional_embedding_settings():
    assert OllamaSettings().embedding_model is None
    assert OllamaSettings().embedding_dimensions is None
    assert (
        OllamaSettings(
            embedding_model="nomic-embed-text", embedding_dimensions=768
        ).embedding_dimensions
        == 768
    )
    with pytest.raises(ValueError, match=".+"):
        OllamaSettings(embedding_dimensions=0)
    with pytest.raises(ValueError, match=".+"):
        OllamaSettings(embedding_dimensions=-1)


def test_ollama_embed_endpoint(monkeypatch):
    posts = []
    instances = []

    class AsyncPool:
        def __init__(self, **kwargs):
            instances.append(self)

        async def post(self, url, **kwargs):
            posts.append((url, kwargs))
            request = httpx.Request("POST", url)
            return httpx.Response(
                200,
                json={"embeddings": [[0.25, 0.75]]},
                request=request,
            )

        async def aclose(self):
            pass

    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", AsyncPool)
    client = OllamaClient("http://ollama.test", "chat-model", 7.0)

    vector = client.embed("cover", model="embed-model")
    client.close()

    assert vector == [0.25, 0.75]
    assert len(instances) == 1
    assert posts[0][0] == "http://ollama.test/api/embed"
    assert posts[0][1]["json"] == {"model": "embed-model", "input": "cover"}


def test_ollama_embed_failures_map_to_intelligence_error(monkeypatch):
    class AsyncPool:
        def __init__(self, **kwargs):
            pass

        async def post(self, url, **kwargs):
            raise httpx.ConnectError("offline")

        async def aclose(self):
            pass

    monkeypatch.setattr("app.intelligence.client.runtime.httpx.AsyncClient", AsyncPool)
    client = OllamaClient("http://ollama.test", "chat-model")
    with pytest.raises(IntelligenceError):
        client.embed("cover")
    client.close()


def test_inference_embed_uses_shared_lock(monkeypatch):
    class FakeClient:
        def __init__(self, **kwargs):
            pass

        def embed(self, text, model=None):
            assert text == "grapple"
            assert model == "embed-model"
            return [1.0, 0.0]

        def close(self):
            pass

    monkeypatch.setattr("app.services.inference_service.OllamaClient", FakeClient)
    from app.config import Settings

    service = OllamaInferenceService(Settings())
    service._embedding_model = "embed-model"
    service._embedding_dimensions = 2
    assert service.embed("grapple") == [1.0, 0.0]
