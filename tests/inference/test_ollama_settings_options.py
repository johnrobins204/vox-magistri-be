"""Tests for OllamaSettings default options / keep_alive and service merging."""

from __future__ import annotations

import pytest

from app.config import OllamaDefaultOptions, OllamaSettings, Settings
from app.intelligence.client import ChatRequestOptions, ModelOptions
from app.services.inference_service import OllamaInferenceService


def test_ollama_settings_accepts_dict_and_default_options():
    s = OllamaSettings(default_options={"num_ctx": 8192, "temperature": 0.2}, keep_alive="15m")
    assert s.default_options == OllamaDefaultOptions(num_ctx=8192, temperature=0.2)
    assert s.keep_alive == "15m"


@pytest.mark.parametrize("bad_keep_alive", [-2, "", "   "])
def test_ollama_settings_rejects_invalid_keep_alive(bad_keep_alive):
    with pytest.raises(ValueError):
        OllamaSettings(keep_alive=bad_keep_alive)


def test_service_resolve_request_options_merges_and_overrides(monkeypatch):
    monkeypatch.setattr(
        "app.services.inference_service.OllamaClient",
        lambda **kw: type("C", (), {"close": lambda self: None})(),
    )
    cfg = Settings(
        ollama=OllamaSettings(
            default_options={"num_ctx": 8192, "temperature": 0.7, "seed": 1},
            keep_alive="10m",
        )
    )
    svc = OllamaInferenceService(cfg)
    assert svc.resolve_request_options(None) == ChatRequestOptions(
        options=ModelOptions(num_ctx=8192, temperature=0.7, seed=1),
        keep_alive="10m",
    )
    assert svc.resolve_request_options(
        ChatRequestOptions(options=ModelOptions(temperature=0.0), format="json", keep_alive=0)
    ) == ChatRequestOptions(
        options=ModelOptions(num_ctx=8192, temperature=0.0, seed=1),
        format="json",
        keep_alive=0,
    )
