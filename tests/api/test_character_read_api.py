"""Canonical character read/list API contract (SPEC-0069 WP-3)."""

from app.models.character.character import Character
from tests.fixtures.session_helpers import AUTH


def _character(character_id: str, name: str) -> dict:
    return {
        "id": character_id,
        "identity": {"name": name},
    }


def _store_character(client, character_id: str, name: str) -> dict:
    response = client.post(
        "/api/v1/sessions",
        json={"character": _character(character_id, name)},
        headers=AUTH,
    )
    assert response.status_code == 201
    return Character.model_validate(_character(character_id, name)).model_dump(mode="json")


def test_get_character_returns_canonical_shape(client):
    expected = _store_character(client, "hero-1", "Aria")

    response = client.get("/api/v1/characters/hero-1", headers=AUTH)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == expected["id"]
    assert body["identity"]["name"] == "Aria"
    assert "format" not in body
    assert "characterId" not in body
    assert set(body) == set(expected)


def test_get_character_unknown_returns_404(client):
    response = client.get("/api/v1/characters/missing", headers=AUTH)

    assert response.status_code == 404
    assert response.json() == {"detail": "Character not found"}


def test_list_characters_is_global_deterministic_and_empty_safe(client):
    response = client.get("/api/v1/characters", headers=AUTH)
    assert response.status_code == 200
    assert response.json() == {"characters": []}

    _store_character(client, "hero-z", "Zed")
    _store_character(client, "hero-a", "Aria")

    response = client.get("/api/v1/characters", headers=AUTH)

    assert response.status_code == 200
    assert [item["id"] for item in response.json()["characters"]] == ["hero-a", "hero-z"]
    assert {item["identity"]["name"] for item in response.json()["characters"]} == {
        "Aria",
        "Zed",
    }


def test_character_routes_require_local_token(client):
    for path in ("/api/v1/characters", "/api/v1/characters/hero-1"):
        response = client.get(path)
        assert response.status_code == 401
        assert response.json() == {"detail": "Missing or invalid token"}


def test_character_routes_have_explicit_response_models_and_openapi(client):
    spec = client.get("/openapi.json").json()

    item_get = spec["paths"]["/api/v1/characters/{character_id}"]["get"]
    list_get = spec["paths"]["/api/v1/characters"]["get"]

    assert item_get["responses"]["200"]["content"]["application/json"]["schema"]["$ref"].endswith(
        "/CharacterResp"
    )
    assert list_get["responses"]["200"]["content"]["application/json"]["schema"]["$ref"].endswith(
        "/CharacterListResp"
    )
