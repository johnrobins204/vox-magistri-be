import asyncio
from dataclasses import FrozenInstanceError

import pytest

from app.config import Settings
from app.intelligence.client import ChatRequestOptions, ModelOptions
from app.repos import SqliteSessionStore
from app.services.inference_service import OllamaInferenceService
from app.type_defs import InferenceRole
from tests.fixtures.session_helpers import wait_idle


@pytest.fixture
def profile_settings() -> Settings:
    return Settings(
        ollama={
            "active_model": "active",
            "verifier_model": "verifier",
            "keep_alive": "10m",
        },
        llm_models={
            "defaults": {
                "num_ctx": 4096,
                "adjudication_temperature": 0.1,
                "narration_temperature": 0.8,
                "think": "low",
                "options": {"top_p": 0.9, "seed": 7},
            },
            "models": {
                "active": {
                    "num_ctx": 8192,
                    "narration_temperature": 0.6,
                    "options": {"top_k": 40},
                },
                "verifier": {
                    "adjudication_temperature": 0.0,
                    "think": True,
                    "options": {"top_p": 0.7, "min_p": 0.05},
                },
            },
        },
    )


@pytest.fixture
def profile_service(monkeypatch, profile_settings):
    monkeypatch.setattr(
        "app.services.inference_service.OllamaClient",
        lambda **kwargs: type("Client", (), {"close": lambda self: None})(),
    )
    service = OllamaInferenceService(profile_settings)
    yield service
    asyncio.run(service.shutdown())


def test_role_resolves_model_and_reports_immutable_metadata_without_transport(
    profile_service, monkeypatch
):
    monkeypatch.setattr(
        profile_service,
        "_client",
        type(
            "NoTransport",
            (),
            {
                "chat": lambda self, *args, **kwargs: pytest.fail("transport called"),
                "chat_stream": lambda self, *args, **kwargs: pytest.fail("transport called"),
                "close": lambda self: None,
            },
        )(),
    )

    adjudication = profile_service.resolve_profile(InferenceRole.ADJUDICATION)
    narration = profile_service.resolve_profile(InferenceRole.NARRATION)

    assert (adjudication.role, adjudication.model) == (
        InferenceRole.ADJUDICATION,
        "verifier",
    )
    assert (narration.role, narration.model) == (InferenceRole.NARRATION, "active")
    with pytest.raises(FrozenInstanceError):
        adjudication.model = "active"  # type: ignore[misc]


def test_profile_merges_defaults_then_model_and_applies_role_temperature_last(
    profile_service,
):
    adjudication = profile_service.resolve_profile(InferenceRole.ADJUDICATION)
    narration = profile_service.resolve_profile(InferenceRole.NARRATION)

    assert adjudication.request_options == ChatRequestOptions(
        options=ModelOptions(
            temperature=0.0,
            top_p=0.7,
            min_p=0.05,
            num_ctx=4096,
            seed=7,
        ),
        keep_alive="10m",
        think=True,
    )
    assert narration.request_options == ChatRequestOptions(
        options=ModelOptions(
            temperature=0.6,
            top_p=0.9,
            top_k=40,
            num_ctx=8192,
            seed=7,
        ),
        keep_alive="10m",
        think="low",
    )
    assert "top_k" not in adjudication.request_options.to_payload()["options"]


def test_profile_validation_and_fallback_to_active_model(profile_service, profile_settings):
    profile_settings.ollama.verifier_model = None
    profile_settings.llm_models.defaults.think = None
    profile_settings.llm_models.models["active"].think = None
    service = OllamaInferenceService(profile_settings)
    try:
        assert service.resolve_profile("adjudication").model == "active"
        assert service.resolve_profile("narration").request_options.think is None
        with pytest.raises(ValueError, match="inference role"):
            service.resolve_profile("summarization")  # type: ignore[arg-type]
    finally:
        asyncio.run(service.shutdown())


def test_caller_may_set_format_and_keep_alive_but_not_profile_options(profile_service, monkeypatch):
    calls = []
    monkeypatch.setattr(
        profile_service._client,
        "chat",
        lambda messages, **kwargs: calls.append(kwargs) or "reply",
        raising=False,
    )

    assert (
        profile_service.generate(
            "hello",
            role=InferenceRole.ADJUDICATION,
            request_options=ChatRequestOptions(format="json", keep_alive=0),
        )
        == "reply"
    )
    assert calls == [
        {
            "model": "verifier",
            "request_options": ChatRequestOptions(
                options=ModelOptions(
                    temperature=0.0,
                    top_p=0.7,
                    min_p=0.05,
                    num_ctx=4096,
                    seed=7,
                ),
                format="json",
                keep_alive=0,
                think=True,
            ),
        }
    ]

    with pytest.raises(ValueError, match="format.*keep_alive"):
        profile_service.generate(
            "hello",
            request_options=ChatRequestOptions(options=ModelOptions(temperature=1.0)),
        )
    with pytest.raises(ValueError, match="format.*keep_alive"):
        profile_service.generate(
            "hello",
            request_options=ChatRequestOptions(think=False),
        )
    with pytest.raises(TypeError):
        profile_service.generate("hello", model="active")  # type: ignore[call-arg]


def test_streamed_calls_use_the_same_role_resolver(profile_service, monkeypatch):
    resolved = []
    original = profile_service.resolve_profile

    def recording(role=InferenceRole.NARRATION, request_options=None):
        resolved.append((role, request_options))
        return original(role, request_options)

    monkeypatch.setattr(profile_service, "resolve_profile", recording)
    monkeypatch.setattr(
        profile_service._client,
        "chat",
        lambda messages, **kwargs: "streamed",
        raising=False,
    )

    async def collect():
        return [
            token
            async for token in profile_service.generate_tokens(
                prompt="hello",
                session_id=None,
                message_id="message",
                role=InferenceRole.NARRATION,
                request_options=ChatRequestOptions(format="json"),
            )
        ]

    assert asyncio.run(collect()) == ["streamed"]
    assert resolved[-1][0] == InferenceRole.NARRATION


def test_direct_and_worker_streaming_resolve_identical_role_profile(profile_service, monkeypatch):
    direct_calls = []
    stream_calls = []
    monkeypatch.setattr(
        profile_service._client,
        "chat",
        lambda messages, **kwargs: direct_calls.append(kwargs) or "direct",
        raising=False,
    )
    monkeypatch.setattr(
        profile_service._client,
        "chat_stream",
        lambda messages, **kwargs: stream_calls.append(kwargs) or iter(["stream"]),
        raising=False,
    )
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"})
    try:
        assert profile_service.generate("hello", role=InferenceRole.NARRATION) == "direct"
        assert profile_service.enqueue(
            session_id="s1",
            message_id="u1",
            prompt="hello",
            store=store,
        )
        wait_idle(profile_service)
    finally:
        store.close()

    assert len(direct_calls) == 1
    assert len(stream_calls) == 1
    assert stream_calls[0] == direct_calls[0]
    assert direct_calls[0] == {
        "model": "active",
        "request_options": ChatRequestOptions(
            options=ModelOptions(
                temperature=0.6,
                top_p=0.9,
                top_k=40,
                num_ctx=8192,
                seed=7,
            ),
            keep_alive="10m",
            think="low",
        ),
    }
