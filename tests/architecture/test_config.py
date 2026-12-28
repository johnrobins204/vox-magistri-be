from pathlib import Path

import pytest

from app.config import get_settings


@pytest.fixture(autouse=True)
def clear_settings_cache():
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_prefixed_environment_overrides_nested_json_settings(monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__ACTIVE_MODEL", "qwen3.5:9b")
    monkeypatch.setenv("VOX_MAGISTRI_DATABASE__URL", "sqlite:///./override.db")

    settings = get_settings()

    assert settings.ollama.active_model == "qwen3.5:9b"
    assert settings.database.url == "sqlite:///./override.db"


def test_only_prefixed_environment_values_become_settings(monkeypatch):
    monkeypatch.setenv("OLLAMA__MODEL", "unprefixed-model")
    monkeypatch.setenv("PATH", "unrelated-value")
    monkeypatch.setenv("DND_HOST", "legacy-host")
    monkeypatch.setenv("UNRELATED", "unrelated-value")
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__ACTIVE_MODEL", "qwen3.5:9b")

    settings = get_settings()

    assert settings.ollama.active_model == "qwen3.5:9b"
    assert settings.server.host == "127.0.0.1"
    assert "PATH" not in settings.model_dump()


def test_environment_override_keeps_nested_lookup_case_insensitive(monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_OlLaMa__AcTiVe_MoDeL", "llama3.1:8b")

    assert get_settings().ollama.active_model == "llama3.1:8b"


def test_invalid_typed_environment_override_fails_validation(monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_SERVER__PORT", "not-a-port")

    with pytest.raises(ValueError, match=".+"):
        get_settings()


def test_readme_documents_only_namespaced_process_configuration():
    readme = Path("README.md").read_text(encoding="utf-8")

    assert "VOX_MAGISTRI_SERVER__HOST" in readme
    assert "VOX_MAGISTRI_SERVER__PORT" in readme
    assert "DND_HOST" not in readme
    assert "DND_PORT" not in readme
    assert "`OLLAMA__MODEL`" not in readme
    assert "`DATABASE__URL`" not in readme
