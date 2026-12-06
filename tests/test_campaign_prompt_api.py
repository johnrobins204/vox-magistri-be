from fastapi.testclient import TestClient

from app.factory import create_app
from app.services.repos import SqliteSessionStore
from tests.session_helpers import AUTH


class _Inference:
    def __init__(self, output="A storm-bound thieves' oath carries the party toward Greyhaven."):
        self.output = output
        self.calls = []
        self.model_loaded = True

    def generate(self, prompt):
        self.calls.append(prompt)
        if isinstance(self.output, Exception):
            raise self.output
        return self.output


def _client():
    store = SqliteSessionStore(":memory:")
    inference = _Inference()
    app = create_app(services={"session": store, "world": store, "inference": inference})
    return store, inference, TestClient(app)


def test_prompt_suggestion_returns_output_and_performs_no_writes():
    store, inference, client = _client()
    entity = store.create_entity(name="Greyhaven", kind="place", notes="A city under siege")

    response = client.post(
        "/api/v1/campaigns/prompt-suggestion",
        json={
            "brief": "  The party owes a smuggler  ",
            "character": {
                "name": "Mira",
                "lineage": "Human",
                "char_class": "Ranger",
                "level": 4,
                "hp_current": 30,
                "hp_max": 30,
                "ac": 15,
                "abilities": {"STR": 12, "DEX": 16, "CON": 14, "INT": 10, "WIS": 13, "CHA": 9},
            },
            "selected_entity_ids": [entity["id"]],
        },
        headers=AUTH,
    )

    assert response.status_code == 200, response.text
    assert response.json() == {
        "prompt": "A storm-bound thieves' oath carries the party toward Greyhaven."
    }
    assert len(inference.calls) == 1
    assert "The party owes a smuggler" in inference.calls[0]
    assert "Greyhaven" in inference.calls[0]
    assert store.get_session("never-created") is None
    assert store._conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0] == 0
    assert store._conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 0


def test_closed_request_rejects_bad_input_before_inference():
    store, inference, client = _client()
    pending = store.create_entity(name="Pending", status="pending")
    canon = store.create_entity(name="Canon")

    bad_bodies = [
        {"brief": "ok", "unexpected": True},
        {"brief": "x" * 4001},
        {"selected_entity_ids": [canon["id"], canon["id"]]},
        {"selected_entity_ids": ["missing"]},
        {"selected_entity_ids": [pending["id"]]},
        {"selected_entity_ids": [canon["id"]] * 13},
        {"selected_entity_ids": ["not a uuid"]},
    ]
    for body in bad_bodies:
        response = client.post(
            "/api/v1/campaigns/prompt-suggestion",
            json=body,
            headers=AUTH,
        )
        assert response.status_code == 422, (body, response.text)
    assert inference.calls == []


def test_inference_unavailable_and_bad_model_output():
    store = SqliteSessionStore(":memory:")
    app = create_app(services={"session": store, "world": store})
    client = TestClient(app)
    assert (
        client.post(
            "/api/v1/campaigns/prompt-suggestion",
            json={},
            headers=AUTH,
        ).status_code
        == 503
    )

    for output in ("", "x" * 8001, RuntimeError("transport failed")):
        inference = _Inference(output)
        app = create_app(services={"session": store, "world": store, "inference": inference})
        response = TestClient(app).post(
            "/api/v1/campaigns/prompt-suggestion",
            json={},
            headers=AUTH,
        )
        assert response.status_code == 502, (type(output).__name__, response.text)


def test_auth_and_openapi_contract():
    store, inference, client = _client()

    response = client.post(
        "/api/v1/campaigns/prompt-suggestion",
        json={},
    )
    assert response.status_code == 401
    assert inference.calls == []

    spec = client.get("/openapi.json").json()
    operation = spec["paths"]["/api/v1/campaigns/prompt-suggestion"]["post"]
    assert "$ref" in operation["requestBody"]["content"]["application/json"]["schema"]
    assert "CampaignPromptSuggestionReq" in str(operation["requestBody"])
    assert operation["responses"]["200"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/CampaignPromptSuggestionResp"
    }
