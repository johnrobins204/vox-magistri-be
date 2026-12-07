from app.deps import get_services


def test_plain_websocket_message_does_not_commit_a_turn(client, app):
    created = client.post(
        "/api/v1/sessions", json={}, headers={"Authorization": "Bearer test-token"}
    )
    assert created.status_code == 201
    session_id = created.json()["session_id"]
    store = get_services()["session"]

    with client.websocket_connect(f"/api/v1/ws/sessions/{session_id}") as websocket:
        websocket.receive_json()
        websocket.send_json({"action": "user_message", "text": "Ordinary free chat"})
        event = websocket.receive_json()
        assert event["type"] == "entry"

    assert store.list_committed_turns(session_id) == []


def test_websocket_ignores_client_kind_and_matches_rest_kind(client, app):
    created = client.post(
        "/api/v1/sessions", json={}, headers={"Authorization": "Bearer test-token"}
    )
    session_id = created.json()["session_id"]
    store = get_services()["session"]

    rest = client.post(
        f"/api/v1/sessions/{session_id}/messages",
        json={"content": "/narrate same kind", "meta": {"kind": "admin"}},
        headers={"Authorization": "Bearer test-token"},
    )
    rest_id = rest.json()["message_id"]

    with client.websocket_connect(f"/api/v1/ws/sessions/{session_id}") as websocket:
        websocket.receive_json()
        websocket.send_json(
            {"action": "user_message", "text": "/narrate same kind", "meta": {"kind": "admin"}}
        )
        event = websocket.receive_json()
        websocket_id = event["entry"]["id"]

    rest_message = store.get_message(session_id, rest_id)
    ws_message = store.get_message(session_id, websocket_id)
    assert rest_message["meta"]["kind"] == "narrative"
    assert ws_message["meta"]["kind"] == "narrative"
