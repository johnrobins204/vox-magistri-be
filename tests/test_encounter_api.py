from tests.session_helpers import AUTH

BASE = "/api/v1/sessions"


def _character():
    return {
        "id": "hero",
        "identity": {"name": "Aria"},
        "hit_points": {"current": 10, "maximum": 10},
        "ac": 15,
        "abilities": {
            "strength": 16,
            "dexterity": 14,
            "constitution": 14,
            "intelligence": 10,
            "wisdom": 10,
            "charisma": 8,
        },
    }


def _new_session(client, character=None):
    payload = None if character is None else {"character": character}
    response = client.post(BASE, json=payload, headers=AUTH)
    assert response.status_code == 201
    return response.json()["session_id"]


def _participant(name="Aria", initiative=18, character_link=False):
    participant = {
        "name": name,
        "side": "player" if character_link else "hostile",
        "initiative": initiative,
        "hp_current": 10,
        "hp_max": 10,
        "conditions": [],
        "character_link": character_link,
    }
    if not character_link:
        participant["npc_profile"] = {
            "combat_stats": {"speed_walk": 30},
            "resources": {
                "features": {
                    "nimble-escape": {
                        "remaining": 1,
                        "maximum": 1,
                        "recharge_on": "turn",
                    }
                }
            },
        }
    return participant


def test_start_get_advance_and_end_canonical_encounter(client):
    session_id = _new_session(client)
    url = f"{BASE}/{session_id}/encounter"
    started = client.post(
        url,
        json={"participants": [_participant("Goblin", 12), _participant("Aria", 18)]},
        headers=AUTH,
    )
    assert started.status_code == 201
    body = started.json()
    assert [participant["name"] for participant in body["participants"]] == ["Aria", "Goblin"]
    assert body["ruleset"] == "5.5e"
    assert all("participant_id" in value for value in body["actor_economies"].values())
    assert client.get(url, headers=AUTH).json() == body
    assert client.post(f"{url}/advance", headers=AUTH).status_code == 200
    assert client.delete(url, headers=AUTH).status_code == 204


def test_openapi_exposes_encounter_routes_and_canonical_models(client):
    schema = client.get("/openapi.json").json()
    assert "/api/v1/sessions/{session_id}/encounter" in schema["paths"]
    assert "EncounterResp" in schema["components"]["schemas"]
    assert "EncounterCreateReq" in schema["components"]["schemas"]
    participant = schema["components"]["schemas"]["EncounterParticipantIn"]
    assert "npc_profile" in participant["properties"]
    assert "economy_profile" not in participant["properties"]


def test_encounter_rejects_old_actor_economy_and_participant_aliases(client):
    session_id = _new_session(client)
    url = f"{BASE}/{session_id}/encounter"
    for extra in (
        {"economy_profile": {}},
        {"actor_economy": {"action_remaining": 1}},
        {"transient_states": {}},
    ):
        response = client.post(
            url,
            json={"participants": [{**_participant(), **extra}]},
            headers=AUTH,
        )
        assert response.status_code == 422
    assert client.get(url, headers=AUTH).status_code == 404


def test_linked_character_uses_only_canonical_hit_points(client):
    session_id = _new_session(client, _character())
    url = f"{BASE}/{session_id}/encounter"
    response = client.post(
        url,
        json={"participants": [_participant(character_link=True)]},
        headers=AUTH,
    )
    assert response.status_code == 201
    participant = response.json()["participants"][0]
    assert participant["hp_current"] == 10
    assert participant["hp_max"] == 10
    assert participant["npc_profile"] is None
