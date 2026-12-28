import json

import pytest
from pydantic import ValidationError

from app.config import get_settings
from app.schemas.v1 import AboutMetadata


def test_llm_meta_01_about_reports_only_effective_role_models(client, monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__ACTIVE_MODEL", "qwen3.5:9b")
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__VERIFIER_MODEL", "ornith-1.5:9b")
    get_settings.cache_clear()

    response = client.get("/api/v1/about")

    assert response.status_code == 200
    assert set(response.json()) == {
        "application_name",
        "application_version",
        "ollama_active_model",
        "ollama_verifier_model",
        "python_version",
        "fastapi_version",
        "pydantic_version",
        "react_version",
        "vite_version",
    }
    assert response.json()["ollama_active_model"] == "qwen3.5:9b"
    assert response.json()["ollama_verifier_model"] == "ornith-1.5:9b"

    get_settings.cache_clear()


def test_llm_meta_01_null_verifier_reports_effective_active_model(client, monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__ACTIVE_MODEL", "qwen3.5:9b")
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__VERIFIER_MODEL", "")
    get_settings.cache_clear()

    body = client.get("/api/v1/about").json()

    assert body["ollama_active_model"] == "qwen3.5:9b"
    assert body["ollama_verifier_model"] == "qwen3.5:9b"

    get_settings.cache_clear()


@pytest.mark.parametrize("missing_field", ["ollama_active_model", "ollama_verifier_model"])
def test_llm_meta_02_about_response_model_rejects_missing_current_fields(missing_field):
    payload = {
        "application_name": "Vox Magistri",
        "application_version": "0.1.0",
        "ollama_active_model": "active",
        "ollama_verifier_model": "verifier",
        "python_version": None,
        "fastapi_version": None,
        "pydantic_version": None,
        "react_version": None,
        "vite_version": None,
    }
    del payload[missing_field]

    with pytest.raises(ValidationError):
        AboutMetadata.model_validate(payload)


def test_llm_meta_02_about_response_model_rejects_legacy_field():
    payload = {
        "application_name": "Vox Magistri",
        "application_version": "0.1.0",
        "ollama_model": "legacy",
        "ollama_active_model": "active",
        "ollama_verifier_model": "verifier",
        "python_version": None,
        "fastapi_version": None,
        "pydantic_version": None,
        "react_version": None,
        "vite_version": None,
    }

    with pytest.raises(ValidationError):
        AboutMetadata.model_validate(payload)


def test_about_versions_resolve_from_checked_in_sources(client):
    body = client.get("/api/v1/about").json()

    assert body["application_name"] == "Vox Magistri"
    assert body["application_version"] == "0.1.0"
    assert body["python_version"]
    assert body["fastapi_version"]
    assert body["pydantic_version"]
    assert body["react_version"] == "18.3.1"
    assert body["vite_version"] == "5.4.21"


def test_about_lookup_failures_are_null(client, monkeypatch):
    import app.metadata as metadata

    def fail_lookup(_name):
        raise metadata.PackageNotFoundError

    monkeypatch.setattr(metadata, "_installed_version", fail_lookup)

    body = client.get("/api/v1/about").json()

    assert body["fastapi_version"] is None
    assert body["pydantic_version"] is None


def test_about_secret_exclusion_and_checked_in_openapi(client):
    body = client.get("/api/v1/about").json()
    forbidden = {"url", "token", "database", "server", "auth", "environment", "settings"}

    assert forbidden.isdisjoint(body)

    runtime = client.get("/openapi.json").json()
    with open("docs/api/openapi.json", encoding="utf-8") as handle:
        checked_in = json.load(handle)

    assert runtime["paths"]["/api/v1/about"] == checked_in["paths"]["/api/v1/about"]
    assert (
        runtime["components"]["schemas"]["AboutMetadata"]
        == checked_in["components"]["schemas"]["AboutMetadata"]
    )
