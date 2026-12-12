from fastapi.testclient import TestClient

from app.factory import create_app
from app.services.build_services import build_services
from app.services.repos import SqliteSessionStore
from tests.session_helpers import AUTH

CHARACTER = {
    "id": "hero-1",
    "identity": {"name": "Aria"},
    "progression": {"classes": [{"class_slug": "fighter", "level": 1}]},
    "hit_points": {"current": 10, "maximum": 20, "temporary": 2},
    "conditions": ["Blessed"],
}


def make_client():
    store = SqliteSessionStore(":memory:")
    repos = {"session": store, "world": None}
    services = build_services(repos, enable_tool_discovery=False)
    app = create_app(services=services)
    return store, TestClient(app)


def test_mutation_post_requires_auth_session_and_character():
    store, client = make_client()
    store.create_session("s-1", CHARACTER)
    url = "/api/v1/sessions/s-1/mutations"

    assert client.post(url, json={"kind": "damage", "amount": 1}).status_code == 401
    assert (
        client.post(
            "/api/v1/sessions/missing/mutations",
            json={"kind": "damage", "amount": 1},
            headers=AUTH,
        ).status_code
        == 404
    )

    missing_store, missing_client = make_client()
    missing_store.create_session("s-empty")
    assert (
        missing_client.post(
            "/api/v1/sessions/s-empty/mutations",
            json={"kind": "damage", "amount": 1},
            headers=AUTH,
        ).status_code
        == 404
    )
    store.close()
    missing_store.close()


def test_mutation_variants_are_closed_and_fail_without_state_or_audit_changes():
    store, client = make_client()
    store.create_session("s-1", CHARACTER)
    url = "/api/v1/sessions/s-1/mutations"

    for payload in (
        {"kind": "unknown", "amount": 1},
        {"kind": "damage", "amount": 0},
        {"kind": "damage", "amount": 1, "extra": True},
        {"kind": "heal", "amount": None},
        {"kind": "level_up", "class_slug": "fighter", "subclass_slug": None},
    ):
        response = client.post(url, json=payload, headers=AUTH)
        assert response.status_code == 422

    assert store.get_character("s-1")["hit_points"]["current"] == 10
    assert store.list_mutation_audit("s-1") == []

    response = client.post(
        url,
        json={"kind": "damage", "amount": 3},
        headers=AUTH,
    )
    assert response.status_code == 200
    assert response.json()["character"]["hit_points"]["current"] == 9
    assert response.json()["audit_id"]
    assert len(store.list_mutation_audit("s-1")) == 1


def test_mutation_audit_listing_is_authenticated():
    store, client = make_client()
    store.create_session("s-1", CHARACTER)
    assert (
        client.post(
            "/api/v1/sessions/s-1/mutations",
            json={"kind": "heal", "amount": 2},
            headers=AUTH,
        ).status_code
        == 200
    )

    assert client.get("/api/v1/sessions/s-1/mutations", headers={}).status_code == 401
    response = client.get("/api/v1/sessions/s-1/mutations", headers=AUTH)
    assert response.status_code == 200
    assert len(response.json()["audits"]) == 1
    store.close()


def test_combat_outcome_is_applied_through_mutation_endpoint():
    store, client = make_client()
    store.create_session("s-1", CHARACTER)
    encounter = {
        "id": "enc-1",
        "active": True,
        "round": 1,
        "active_participant_id": "part-1",
        "participants": [
            {
                "id": "part-1",
                "name": "Aria",
                "side": "player",
                "initiative": 18,
                "hp_current": 10,
                "hp_max": 20,
                "conditions": ["Blessed"],
                "character_link": True,
                "order": 0,
            }
        ],
    }
    store.save_encounter("s-1", encounter)

    response = client.post(
        "/api/v1/sessions/s-1/mutations",
        json={"kind": "damage", "amount": 3, "participant_id": "part-1"},
        headers=AUTH,
    )

    assert response.status_code == 200
    assert response.json()["character"]["hit_points"]["current"] == 9
    assert response.json()["encounter"]["participants"][0]["hp_current"] == 9
    assert len(store.list_mutation_audit("s-1")) == 1
    store.close()
