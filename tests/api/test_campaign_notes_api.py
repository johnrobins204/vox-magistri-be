from datetime import UTC, datetime, timedelta

from app.deps import get_world_store
from tests.fixtures.session_helpers import AUTH

NOTES = "/api/v1/world/notes"


def _session(client):
    response = client.post("/api/v1/sessions", json={}, headers=AUTH)
    assert response.status_code == 201
    return response.json()["session_id"]


def test_campaign_note_api_crud_and_openapi(client):
    session_id = _session(client)
    assert client.get(NOTES, headers=AUTH).status_code == 422
    assert client.get(NOTES, params={"session_id": session_id}, headers=AUTH).json() == {
        "notes": []
    }

    created = client.post(
        NOTES,
        params={"session_id": session_id},
        json={"title": "Camp", "content": "Keep this"},
        headers=AUTH,
    )
    assert created.status_code == 201
    note = created.json()
    assert datetime.fromisoformat(note["created_at"]).utcoffset().total_seconds() == 0

    url = f"{NOTES}/{note['id']}"
    patched = client.patch(url, json={"title": "Renamed"}, headers=AUTH)
    assert patched.status_code == 200
    assert patched.json()["content"] == "Keep this"

    assert client.patch(url, json={"title": None}, headers=AUTH).status_code == 422
    assert client.patch(url, json={"unexpected": True}, headers=AUTH).status_code == 422
    assert client.delete(url, headers=AUTH).status_code == 204
    assert client.get(url, headers=AUTH).status_code == 404

    spec = client.get("/openapi.json").json()
    assert NOTES in spec["paths"]
    assert f"{NOTES}/{{note_id}}" in spec["paths"]


def test_campaign_note_api_auth_and_utc_normalization(client):
    session_id = _session(client)
    assert client.get(NOTES, params={"session_id": session_id}).status_code == 401
    assert (
        client.post(
            NOTES,
            params={"session_id": session_id},
            json={"title": "Secret"},
        ).status_code
        == 401
    )

    store = get_world_store()
    store._conn.execute(
        "INSERT INTO campaign_notes "
        "(id, session_id, title, content, created_at, updated_at) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (
            "offset-note",
            session_id,
            "Offset",
            "",
            "2026-01-01T12:00:00+05:00",
            "2026-01-01T12:00:00-04:00",
        ),
    )
    store._conn.commit()

    response = client.get(f"{NOTES}/offset-note", headers=AUTH)
    assert response.status_code == 200
    body = response.json()
    assert datetime.fromisoformat(body["created_at"]) == datetime(2026, 1, 1, 7, tzinfo=UTC)
    assert datetime.fromisoformat(body["updated_at"]) == datetime(2026, 1, 1, 16, tzinfo=UTC)
    assert datetime.fromisoformat(body["updated_at"]).utcoffset() == timedelta(0)
