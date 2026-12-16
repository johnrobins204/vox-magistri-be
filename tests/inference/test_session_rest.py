"""REST message routes and removal of retired session streaming routes."""

import asyncio
import uuid

import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from app.factory import create_app
from app.repos import SqliteSessionStore
from tests.fixtures.session_helpers import AUTH, FakeInference, make_stub_service, wait_idle


def _new_session(client: TestClient) -> str:
    resp = client.post("/api/v1/sessions", headers=AUTH)
    assert resp.status_code == 201
    return resp.json()["session_id"]


def test_rest_post_message_response_shape(stub_client):
    sid = _new_session(stub_client)

    resp = stub_client.post(
        f"/api/v1/sessions/{sid}/messages", json={"content": "hello"}, headers=AUTH
    )

    assert resp.status_code == 202
    body = resp.json()
    assert {"message_id", "status", "queue_position"} <= set(body)
    uuid.UUID(body["message_id"])
    assert body["status"] == "queued"
    assert resp.headers["Location"] == f"/api/v1/sessions/{sid}/messages/{body['message_id']}"


def test_rest_post_message_idempotent(stub_client, stub_svc):
    sid = _new_session(stub_client)
    payload = {"content": "hello", "client_message_id": "c-rest-1"}

    first = stub_client.post(f"/api/v1/sessions/{sid}/messages", json=payload, headers=AUTH)
    second = stub_client.post(f"/api/v1/sessions/{sid}/messages", json=payload, headers=AUTH)

    assert first.status_code == 202
    assert second.status_code == 200
    assert second.json()["message_id"] == first.json()["message_id"]
    assert "status" in second.json()

    wait_idle(stub_svc)
    body = stub_client.get(f"/api/v1/sessions/{sid}/messages", headers=AUTH).json()
    messages = body["messages"]
    assert body["next_cursor"] is None
    assert body["total"] == 2
    assert len(messages) == 2
    assert [m["role"] for m in messages] == ["user", "assistant"]


def test_message_resp_exposes_canon(stub_client, stub_svc):
    sid = _new_session(stub_client)
    posted = stub_client.post(
        f"/api/v1/sessions/{sid}/messages", json={"content": "hello"}, headers=AUTH
    ).json()
    wait_idle(stub_svc)

    one = stub_client.get(f"/api/v1/sessions/{sid}/messages/{posted['message_id']}", headers=AUTH)
    listed = stub_client.get(f"/api/v1/sessions/{sid}/messages", headers=AUTH)

    assert one.status_code == 200
    assert one.json()["canon"] is True
    assert listed.status_code == 200
    assert len(listed.json()["messages"]) == 2
    assert all(m["canon"] is True for m in listed.json()["messages"])


def test_rest_post_message_queue_full_returns_429(session_store):
    app = create_app(services={"inference": FakeInference(accept=False), "session": session_store})
    with TestClient(app) as client:
        sid = _new_session(client)

        resp = client.post(
            f"/api/v1/sessions/{sid}/messages", json={"content": "hello"}, headers=AUTH
        )

        assert resp.status_code == 429
        assert resp.headers["Retry-After"] == "5"
        body = resp.json()
        assert body["status"] == "queued_full"
        assert body["retry_after"] == 5
        assert "message_id" in body
        # The user message stays stored when the queue rejects it.
        stored = session_store.list_messages(sid)
        assert [m["id"] for m in stored] == [body["message_id"]]


def test_session_routes_keep_store_available_during_lifespan(stub_svc, session_store):
    app = create_app(services={"inference": stub_svc, "session": session_store})

    with TestClient(app) as client:
        sid = _new_session(client)
        response = client.get(f"/api/v1/sessions/{sid}/messages", headers=AUTH)

        assert response.status_code == 200
        assert response.json() == {"messages": [], "next_cursor": None, "total": 0}


def test_session_message_routes_have_explicit_openapi_response_models(stub_client):
    paths = stub_client.app.openapi()["paths"]
    prefix = "/api/v1/sessions/{session_id}/messages"

    assert paths[prefix]["get"]["responses"]["200"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/MessageListResp"
    }
    assert paths[f"{prefix}/{{message_id}}/status"]["get"]["responses"]["200"]["content"][
        "application/json"
    ]["schema"] == {"$ref": "#/components/schemas/MessageStatusResp"}
    assert paths[f"{prefix}/{{message_id}}/cancel"]["post"]["responses"]["200"]["content"][
        "application/json"
    ]["schema"] == {"$ref": "#/components/schemas/MessageCancelResp"}

    post_responses = paths[prefix]["post"]["responses"]
    assert post_responses["200"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/MessageSubmitResp"
    }
    assert post_responses["202"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/MessageSubmitResp"
    }
    assert post_responses["429"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/MessageQueueFullResp"
    }
    assert post_responses["429"]["headers"]["Retry-After"]["schema"] == {"type": "integer"}

    regenerate_responses = paths[f"{prefix}/{{message_id}}/regenerate"]["post"]["responses"]
    assert regenerate_responses["202"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/MessageSubmitResp"
    }
    assert regenerate_responses["429"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/MessageQueueFullResp"
    }
    assert regenerate_responses["429"]["headers"]["Retry-After"]["schema"] == {"type": "integer"}


def test_rest_post_message_too_long_is_400(stub_client, session_store):
    sid = _new_session(stub_client)

    resp = stub_client.post(
        f"/api/v1/sessions/{sid}/messages", json={"content": "x" * (1024 * 4 + 1)}, headers=AUTH
    )

    assert resp.status_code == 400
    assert session_store.list_messages(sid) == []


def test_rest_post_message_unknown_session_is_404(stub_client):
    resp = stub_client.post("/api/v1/sessions/nope/messages", json={"content": "hi"}, headers=AUTH)

    assert resp.status_code == 404


def _route_paths(routes):
    """All route paths, descending into included routers (FastAPI wraps them)."""
    for route in routes:
        path = getattr(route, "path", None)
        if path:
            yield path
        inner = getattr(route, "original_router", None)
        if inner is not None:
            yield from _route_paths(inner.routes)


def test_retired_stream_endpoints_are_removed(stub_client):
    # app.routes only lists the wrapper for included routers, so walk into them.
    paths = set(_route_paths(stub_client.app.routes))
    assert "/api/v1/stream" not in paths
    retired_suffix = "/messages/" + "{message_id}" + "/str" + "eam"
    assert not any(path.endswith(retired_suffix) for path in paths)

    with pytest.raises(WebSocketDisconnect), stub_client.websocket_connect("/api/v1/stream"):
        pass
    # With a valid Bearer header the removed route would accept; it must not.
    with (
        pytest.raises(WebSocketDisconnect),
        stub_client.websocket_connect("/api/v1/stream", headers=AUTH),
    ):
        pass


def test_cancel_rest_adapter_validates_ids_and_delegates():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_message("s1", "u1", {"role": "user", "content": "hello"}, status="running")
    service = make_stub_service()
    try:
        with TestClient(create_app(services={"inference": service, "session": store})) as client:
            missing = client.post(
                "/api/v1/sessions/missing/messages/u1/cancel",
                headers=AUTH,
            )
            assert missing.status_code == 404

            response = client.post(
                "/api/v1/sessions/s1/messages/u1/cancel",
                headers=AUTH,
            )
            assert response.status_code == 200
            assert response.json()["cancelled"] is True
            assert store.get_message("s1", "u1")["status"] == "cancelled"
    finally:
        asyncio.run(service.shutdown())
        store.close()
