from tests.session_helpers import AUTH

BASE = "/api/v1/sessions"


def _new_session(client, character=None):
    payload = None if character is None else {"character": character}
    response = client.post(f"{BASE}", json=payload, headers=AUTH)
    assert response.status_code == 201
    return response.json()["session_id"]


def _participant(name="Aria", initiative=18, character_link=False):
    return {
        "name": name,
        "side": "player" if character_link else "hostile",
        "initiative": initiative,
        "hp_current": 10,
        "hp_max": 10,
        "conditions": [],
        "character_link": character_link,
    }


def test_start_get_advance_update_and_end(client):
    session_id = _new_session(client)
    url = f"{BASE}/{session_id}/encounter"

    started = client.post(
        url,
        json={"participants": [_participant("Goblin", 12), _participant("Aria", 18)]},
        headers=AUTH,
    )
    assert started.status_code == 201
    body = started.json()
    assert [p["name"] for p in body["participants"]] == ["Aria", "Goblin"]

    current = client.get(url, headers=AUTH)
    assert current.status_code == 200
    assert current.json() == body

    advanced = client.post(f"{url}/advance", headers=AUTH)
    assert advanced.status_code == 200
    assert advanced.json()["active_participant_id"] == body["participants"][1]["id"]

    patched = client.patch(
        f"{url}/participants/{body['participants'][1]['id']}",
        json={"hp_current": 3, "conditions": [" Poisoned ", "poisoned"]},
        headers=AUTH,
    )
    assert patched.status_code == 405
    ended = client.delete(url, headers=AUTH)
    assert ended.status_code == 204
    assert client.get(url, headers=AUTH).status_code == 404


def test_openapi_exposes_encounter_routes_and_models(client):
    schema = client.get("/openapi.json").json()

    assert "/api/v1/sessions/{session_id}/encounter" in schema["paths"]
    assert "/api/v1/sessions/{session_id}/encounter/advance" in schema["paths"]
    assert "EncounterResp" in schema["components"]["schemas"]
    assert "EncounterCreateReq" in schema["components"]["schemas"]


def test_structural_encounter_input_rejects_economy_overrides(client):
    session_id = _new_session(client)
    response = client.post(
        f"{BASE}/{session_id}/encounter",
        json={
            "participants": [
                {
                    **_participant("Goblin", 12),
                    "ruleset": "5.5e",
                    "actor_economy": {"action_remaining": 99},
                }
            ]
        },
        headers=AUTH,
    )
    assert response.status_code == 422


def test_start_active_and_unknown_session_errors(client):
    session_id = _new_session(client)
    url = f"{BASE}/{session_id}/encounter"
    payload = {"participants": [_participant()]}

    assert client.post(url, json=payload, headers=AUTH).status_code == 201
    assert client.post(url, json=payload, headers=AUTH).status_code == 400
    assert client.get(f"{BASE}/missing/encounter", headers=AUTH).status_code == 404


def test_participant_errors_and_empty_encounter_shape_are_stable(client):
    character = {
        "id": "hero",
        "name": "Aria",
        "lineage": "",
        "species_id": None,
        "char_class": "fighter",
        "level": 1,
        "hp_current": 10,
        "hp_max": 10,
        "ac": 15,
        "abilities": {"STR": 16, "DEX": 14, "CON": 14, "INT": 10, "WIS": 10, "CHA": 8},
        "conditions": [],
    }
    session_id = _new_session(client, character)
    url = f"{BASE}/{session_id}/encounter"
    started = client.post(
        url,
        json={"participants": [_participant(character_link=True)]},
        headers=AUTH,
    ).json()
    participant_id = started["participants"][0]["id"]

    assert (
        client.post(
            f"{url}/participants",
            json=_participant("Second Hero", character_link=True),
            headers=AUTH,
        ).status_code
        == 400
    )
    assert (
        client.patch(
            f"{url}/participants/missing",
            json={"hp_current": 1},
            headers=AUTH,
        ).status_code
        == 405
    )
    assert (
        client.patch(
            f"{url}/participants/{participant_id}",
            json={"hp_current": None},
            headers=AUTH,
        ).status_code
        == 405
    )
    removed = client.delete(f"{url}/participants/{participant_id}", headers=AUTH)
    assert removed.status_code == 200
    assert removed.json() is None


def test_linked_combat_mutation_reaches_session_character(client):
    character = {
        "id": "hero",
        "name": "Aria",
        "lineage": "",
        "species_id": None,
        "char_class": "fighter",
        "level": 1,
        "hp_current": 10,
        "hp_max": 10,
        "ac": 15,
        "abilities": {"STR": 16, "DEX": 14, "CON": 14, "INT": 10, "WIS": 10, "CHA": 8},
        "conditions": [],
    }
    session_id = _new_session(client, character)
    url = f"{BASE}/{session_id}/encounter"
    encounter = client.post(
        url,
        json={"participants": [_participant(character_link=True)]},
        headers=AUTH,
    ).json()
    participant_id = encounter["participants"][0]["id"]

    response = client.post(
        f"/api/v1/sessions/{session_id}/mutations",
        json={"kind": "damage", "amount": 8, "participant_id": participant_id},
        headers=AUTH,
    )

    assert response.status_code == 200
    snapshot = client.get(f"/api/v1/intel/sessions/{session_id}/snapshot", headers=AUTH)
    assert snapshot.status_code == 200
    assert session_store_character(client, session_id) == {
        "hp_current": 2,
        "conditions": [],
    }


def session_store_character(client, session_id):
    from app.deps import get_session_store

    store = get_session_store()
    character = store.get_character(session_id)
    return {
        "hp_current": character["hp_current"],
        "conditions": character["conditions"],
    }
