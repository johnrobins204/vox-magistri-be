"""Campaign setup session creation (SPEC-0039 WP-3)."""

from fastapi.testclient import TestClient

from app.factory import create_app
from app.repos import SqliteSessionStore
from tests.fixtures.session_helpers import AUTH


def _client():
    store = SqliteSessionStore(":memory:")
    app = create_app(services={"session": store, "world": store})
    return store, TestClient(app)


def test_legacy_create_without_setup_remains_compatible():
    store, client = _client()

    response = client.post("/api/v1/sessions", headers=AUTH)

    assert response.status_code == 201, response.text
    body = response.json()
    assert set(body) == {"session_id", "capabilities"}
    assert body["capabilities"] == {"streaming": True}
    assert response.headers["location"].endswith(f"/{body['session_id']}")
    assert store.get_character(body["session_id"]) is None
    assert store.get_campaign_setup(body["session_id"]) is None


def test_campaign_setup_persists_atomically_and_returns_compatible_response():
    store, client = _client()
    first = store.create_entity(name="Mira")
    second = store.create_entity(name="Aldric")

    response = client.post(
        "/api/v1/sessions",
        json={
            "campaign_setup": {
                "prompt": "Storm over Greyhaven",
                "selected_entity_ids": [second["id"], first["id"]],
            }
        },
        headers=AUTH,
    )

    assert response.status_code == 201, response.text
    body = response.json()
    assert set(body) == {"session_id", "capabilities"}
    assert store.get_campaign_setup(body["session_id"]) == {
        "prompt": "Storm over Greyhaven",
        "selected_entity_ids": [second["id"], first["id"]],
    }


def test_invalid_setup_returns_422_and_creates_no_session():
    store, client = _client()
    canon = store.create_entity(name="Canon")
    pending = store.create_entity(name="Pending", status="pending")

    bad_bodies = [
        {"campaign_setup": {"prompt": " ", "selected_entity_ids": []}},
        {"campaign_setup": {"prompt": "x" * 8001, "selected_entity_ids": []}},
        {
            "campaign_setup": {
                "prompt": "Begin",
                "selected_entity_ids": [canon["id"], canon["id"]],
            }
        },
        {
            "campaign_setup": {
                "prompt": "Begin",
                "selected_entity_ids": [canon["id"]] * 13,
            }
        },
        {
            "campaign_setup": {
                "prompt": "Begin",
                "selected_entity_ids": ["missing"],
            }
        },
        {
            "campaign_setup": {
                "prompt": "Begin",
                "selected_entity_ids": [pending["id"]],
            }
        },
        {
            "campaign_setup": {
                "prompt": "Begin",
                "selected_entity_ids": [],
                "unexpected": True,
            }
        },
    ]

    for body in bad_bodies:
        response = client.post("/api/v1/sessions", json=body, headers=AUTH)
        assert response.status_code == 422, (body, response.text)

    assert store._db.conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 0
    assert (
        store._db.conn.execute("SELECT COUNT(*) FROM session_campaign_entities").fetchone()[0] == 0
    )


def test_openapi_exposes_only_closed_campaign_setup_fields():
    store, client = _client()

    spec = client.get("/openapi.json").json()
    req_name = next(
        name
        for name, schema in spec["components"]["schemas"].items()
        if name == "SessionCreateReq"
        or (
            "properties" in schema
            and "character" in schema["properties"]
            and "campaign_setup" in schema["properties"]
        )
    )
    req_schema = spec["components"]["schemas"][req_name]

    assert set(req_schema["properties"]) == {"character", "campaign_setup"}
    setup_ref = req_schema["properties"]["campaign_setup"]["anyOf"][0]["$ref"]
    setup_name = setup_ref.rsplit("/", 1)[-1]
    setup_schema = spec["components"]["schemas"][setup_name]
    assert set(setup_schema["properties"]) == {"prompt", "selected_entity_ids"}
