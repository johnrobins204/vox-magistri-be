import json

from app.config import get_settings


def test_about_contract_reports_effective_model(client, monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_OLLAMA__MODEL", "qwen3:test")
    get_settings.cache_clear()

    response = client.get("/api/v1/about")

    assert response.status_code == 200
    assert set(response.json()) == {
        "application_name",
        "application_version",
        "ollama_model",
        "python_version",
        "fastapi_version",
        "pydantic_version",
        "react_version",
        "vite_version",
    }
    assert response.json()["ollama_model"] == "qwen3:test"

    get_settings.cache_clear()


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
