"""Canonical character create/update/delete API contract."""

from tests.fixtures.session_helpers import AUTH


def _character(character_id: str, name: str, notes: str = "") -> dict:
    return {
        "id": character_id,
        "identity": {"name": name},
        "notes": notes,
    }


def test_create_update_and_delete_character(client):
    create_resp = client.post(
        "/api/v1/characters",
        json=_character("hero-1", "Aria", "Scout"),
        headers=AUTH,
    )
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["id"] == "hero-1"
    assert created["identity"]["name"] == "Aria"
    assert created["notes"] == "Scout"

    dup_resp = client.post(
        "/api/v1/characters",
        json=_character("hero-1", "Aria Duplicate"),
        headers=AUTH,
    )
    assert dup_resp.status_code == 409

    update_resp = client.put(
        "/api/v1/characters/hero-1",
        json=_character("hero-1", "Aria Swift", "Veteran Scout"),
        headers=AUTH,
    )
    assert update_resp.status_code == 200
    updated = update_resp.json()
    assert updated["identity"]["name"] == "Aria Swift"
    assert updated["notes"] == "Veteran Scout"

    mismatch_resp = client.put(
        "/api/v1/characters/hero-1",
        json=_character("hero-2", "Wrong ID"),
        headers=AUTH,
    )
    assert mismatch_resp.status_code == 422

    delete_resp = client.delete("/api/v1/characters/hero-1", headers=AUTH)
    assert delete_resp.status_code == 204

    missing_get = client.get("/api/v1/characters/hero-1", headers=AUTH)
    assert missing_get.status_code == 404


def test_update_and_delete_missing_character_return_404(client):
    put_resp = client.put(
        "/api/v1/characters/does-not-exist",
        json=_character("does-not-exist", "Ghost"),
        headers=AUTH,
    )
    assert put_resp.status_code == 404

    del_resp = client.delete("/api/v1/characters/does-not-exist", headers=AUTH)
    assert del_resp.status_code == 404


def test_write_routes_require_local_token(client):
    assert client.post("/api/v1/characters", json=_character("h1", "A")).status_code == 401
    assert client.put("/api/v1/characters/h1", json=_character("h1", "A")).status_code == 401
    assert client.delete("/api/v1/characters/h1").status_code == 401
