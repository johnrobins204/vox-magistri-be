"""Tests for current Ollama settings and role-profile request options."""

from __future__ import annotations

import asyncio

import pytest

from app.config import LLMModelDefaults, OllamaSettings, Settings
from app.intelligence.client import ChatRequestOptions, ModelOptions
from app.services.inference_service import OllamaInferenceService
from app.type_defs import InferenceRole


def test_ollama_settings_accepts_current_shape():
    settings = OllamaSettings(
        active_model="qwen3.5:9b",
        verifier_model=None,
        keep_alive="15m",
    )

    assert settings.active_model == "qwen3.5:9b"
    assert settings.verifier_model is None
    assert settings.keep_alive == "15m"


@pytest.mark.parametrize("bad_keep_alive", [-2, "", "   "])
def test_ollama_settings_rejects_invalid_keep_alive(bad_keep_alive):
    with pytest.raises(ValueError):
        OllamaSettings(keep_alive=bad_keep_alive)


def test_service_resolves_role_defaults_and_per_call_format(monkeypatch):
    monkeypatch.setattr(
        "app.services.inference_service.OllamaClient",
        lambda **kwargs: type("C", (), {"close": lambda self: None})(),
    )
    config = Settings(
        ollama={
            "active_model": "active",
            "verifier_model": "verifier",
            "keep_alive": "10m",
        },
        llm_models={
            "defaults": {
                "num_ctx": 8192,
                "adjudication_temperature": 0.15,
                "narration_temperature": 0.7,
                "options": {"seed": 1},
            },
            "models": {
                "active": "Active Model",
                "verifier": "Verifier Model",
            },
        },
    )
    service = OllamaInferenceService(config)
    try:
        assert service.resolve_profile(InferenceRole.NARRATION).request_options == (
            ChatRequestOptions(
                options=ModelOptions(num_ctx=8192, temperature=0.7, seed=1),
                keep_alive="10m",
            )
        )
        assert service.resolve_profile(
            InferenceRole.ADJUDICATION,
            ChatRequestOptions(format="json", keep_alive=0),
        ).request_options == ChatRequestOptions(
            options=ModelOptions(num_ctx=8192, temperature=0.15, seed=1),
            format="json",
            keep_alive=0,
        )
    finally:
        asyncio.run(service.shutdown())


def test_llm_defaults_are_closed_and_typed():
    defaults = LLMModelDefaults(
        num_ctx=4096,
        adjudication_temperature=0.15,
        narration_temperature=0.75,
    )

    assert defaults.num_ctx == 4096
    with pytest.raises(ValueError):
        LLMModelDefaults(unknown_option=True)  # type: ignore[call-arg]
