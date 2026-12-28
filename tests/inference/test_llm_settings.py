import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.config import Settings, SettingsConfigurationError, _load_json, get_settings


@pytest.fixture(autouse=True)
def clear_settings_cache():
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def _settings_json(**updates):
    data = {
        "ollama": {
            "active_model": "writer",
            "verifier_model": "judge",
        },
        "llm_models": {
            "defaults": {
                "num_ctx": 4096,
                "adjudication_temperature": 0.15,
                "narration_temperature": 0.75,
                "think": None,
                "options": {"top_p": 0.9},
            },
            "models": {
                "writer": "Writer display name",
                "judge": {
                    "display_name": "Judge display name",
                    "num_ctx": 8192,
                    "options": {"top_k": 40},
                },
            },
        },
    }
    data.update(updates)
    return data


def _write_settings(directory: Path, data) -> None:
    (directory / "settings.json").write_text(
        json.dumps(data, separators=(",", ":")),
        encoding="utf-8",
    )


def test_valid_llm_settings_are_typed_and_support_named_profile_overrides():
    settings = Settings(**_settings_json())

    assert settings.ollama.active_model == "writer"
    assert settings.ollama.verifier_model == "judge"
    assert settings.llm_models.defaults.num_ctx == 4096
    assert settings.llm_models.defaults.options.top_p == 0.9
    assert settings.llm_models.models["writer"].display_name == "Writer display name"
    assert settings.llm_models.models["judge"].num_ctx == 8192
    assert settings.llm_models.models["judge"].options.top_k == 40


def test_omitted_verifier_model_remains_none():
    data = _settings_json()
    del data["ollama"]["verifier_model"]

    assert Settings(**data).ollama.verifier_model is None


@pytest.mark.parametrize("field", ["active_model", "verifier_model"])
def test_selected_model_ids_must_exist(field):
    data = _settings_json()
    data["ollama"][field] = "missing"

    with pytest.raises(ValidationError, match=field):
        Settings(**data)


@pytest.mark.parametrize(
    ("mutation", "match"),
    [
        (lambda data: data["llm_models"]["defaults"].update(num_ctx=0), "num_ctx"),
        (
            lambda data: data["llm_models"]["defaults"]["options"].update(top_p=1.1),
            "top_p",
        ),
        (
            lambda data: data["llm_models"]["models"]["judge"].update(unknown=True),
            "unknown",
        ),
    ],
)
def test_invalid_profile_values_and_unknown_fields_fail_validation(mutation, match):
    data = _settings_json()
    mutation(data)

    with pytest.raises(ValidationError, match=match):
        Settings(**data)


def test_strict_settings_json_fixture_loads(tmp_path):
    _write_settings(tmp_path, _settings_json())
    loaded = Settings(**_load_json(str(tmp_path / "settings.json")))

    assert loaded.ollama.active_model == "writer"
    assert loaded.llm_models.models["judge"].display_name == "Judge display name"


@pytest.mark.parametrize(
    "content",
    [
        '{"ollama":',
        """{
          // comments are not JSON
          "ollama": {}
        }""",
    ],
)
def test_malformed_json_and_comments_raise_visible_configuration_errors(tmp_path, content):
    path = tmp_path / "settings.json"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(SettingsConfigurationError, match="settings.json"):
        _load_json(str(path))


@pytest.mark.parametrize("legacy_field", ["model", "default_options"])
def test_legacy_ollama_fields_are_rejected(legacy_field):
    data = _settings_json()
    data["ollama"][legacy_field] = "legacy"

    with pytest.raises(ValidationError, match=legacy_field):
        Settings(**data)


@pytest.mark.parametrize("legacy_field", ["MODEL", "DEFAULT_OPTIONS"])
def test_environment_overrides_cannot_recreate_legacy_fields(tmp_path, monkeypatch, legacy_field):
    _write_settings(tmp_path, _settings_json())
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv(f"VOX_MAGISTRI_OLLAMA__{legacy_field}", "legacy")

    with pytest.raises(SettingsConfigurationError, match=legacy_field.lower()):
        get_settings()


def test_checked_in_settings_is_strict_json_without_legacy_fields():
    data = _load_json("settings.json")

    assert "model" not in data["ollama"]
    assert "default_options" not in data["ollama"]
    Settings(**data)
