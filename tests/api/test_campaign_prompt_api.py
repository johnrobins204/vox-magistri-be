import json

from fastapi.testclient import TestClient

from app.factory import create_app
from app.models.character import Character
from app.repos import SqliteSessionStore
from app.type_defs import InferenceRole
from tests.fixtures.session_helpers import AUTH


class _Inference:
    def __init__(self, output="A storm-bound thieves' oath carries the party toward Greyhaven."):
        self.output = output
        self.calls = []
        self.model_loaded = True

    def generate(self, prompt, *, role):
        self.calls.append((prompt, role))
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
    character = Character.model_validate(
        {
            "id": "hero-mira",
            "identity": {"name": "Mira", "species_slug": "human"},
            "progression": {"classes": [{"class_slug": "ranger", "level": 4}]},
            "hit_points": {
                "current": 30,
                "maximum": 30,
                "temporary": 0,
            },
            "ac": 15,
            "abilities": {
                "strength": 12,
                "dexterity": 16,
                "constitution": 14,
                "intelligence": 10,
                "wisdom": 13,
                "charisma": 9,
            },
        }
    ).model_dump(mode="json")

    response = client.post(
        "/api/v1/campaigns/prompt-suggestion",
        json={
            "brief": "  The party owes a smuggler  ",
            "character": character,
            "selected_entity_ids": [entity["id"]],
        },
        headers=AUTH,
    )

    assert response.status_code == 200, response.text
    assert response.json() == {
        "prompt": "A storm-bound thieves' oath carries the party toward Greyhaven."
    }
    assert len(inference.calls) == 1
    prompt, role = inference.calls[0]
    assert role == InferenceRole.NARRATION
    assert "The party owes a smuggler" in prompt
    assert "Greyhaven" in prompt
    hero = prompt.split("Hero:\n", 1)[1].split("\n\n", 1)[0]
    assert json.loads(hero)["identity"]["name"] == character["identity"]["name"]
    assert json.loads(hero)["hit_points"]["current"] == character["hit_points"]["current"]
    assert store.get_session("never-created") is None
    assert store._db.conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0] == 0
    assert store._db.conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 0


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
