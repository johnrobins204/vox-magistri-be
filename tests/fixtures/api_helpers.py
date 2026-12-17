from tests.fixtures.session_helpers import AUTH


def create_session(client) -> str:
    response = client.post("/api/v1/sessions", json={}, headers=AUTH)
    assert response.status_code == 201
    return response.json()["session_id"]


def websocket_url(session_id: str) -> str:
    return f"/api/v1/ws/sessions/{session_id}?token=dev"


def post_message(client, session_id: str, content: str):
    response = client.post(
        f"/api/v1/sessions/{session_id}/messages",
        json={"content": content},
        headers=AUTH,
    )
    assert response.status_code == 202
    return response


def message_by_id(messages, message_id):
    return next(message for message in messages if message["id"] == message_id)
