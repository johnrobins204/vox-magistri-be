"""Local token boundaries for HTTP and WebSocket transports (SPEC-0050 WP-1)."""

from __future__ import annotations

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from app.config import get_settings
from app.deps import require_local_token
from app.factory import create_app
from app.repos import SqliteSessionStore

AUTH = {"Authorization": "Bearer dev"}


@pytest.mark.parametrize(
    "authorization",
    [None, "", "dev", "Basic dev", "Bearer", "Bearer wrong"],
)
def test_require_local_token_rejects_missing_malformed_and_wrong_values(authorization):
    with pytest.raises(HTTPException) as exc:
        require_local_token(authorization)

    assert exc.value.status_code == 401
    assert exc.value.detail == "Missing or invalid token"


def test_require_local_token_accepts_exact_configured_bearer():
    assert require_local_token("Bearer dev") == "dev"


def test_require_local_token_uses_fresh_configured_override(monkeypatch):
    get_settings.cache_clear()
    monkeypatch.setenv("VOX_MAGISTRI_AUTH__LOCAL_DEV_TOKEN", "local-secret")
    get_settings.cache_clear()
    try:
        assert require_local_token("Bearer local-secret") == "local-secret"
        with pytest.raises(HTTPException):
            require_local_token("Bearer dev")
    finally:
        get_settings.cache_clear()


class CountingStore(SqliteSessionStore):
    def __init__(self):
        super().__init__(":memory:")
        self.reads = 0
        self.writes = 0

    def create_session(self, *args, **kwargs):
        self.writes += 1
        return super().create_session(*args, **kwargs)

    def get_session(self, *args, **kwargs):
        self.reads += 1
        return super().get_session(*args, **kwargs)

    def reset_counts(self):
        self.reads = 0
        self.writes = 0


class CountingToolService:
    def __init__(self):
        self.calls = 0

    def list_tools(self):
        self.calls += 1
        return {}

    def list_tool_descriptions(self):
        self.calls += 1
        return {}

    def invoke(self, tool_name, args, client_context):
        self.calls += 1
        return {"text": f"{tool_name}:{args}", "meta": client_context}


class CountingInference:
    def __init__(self):
        self.calls = 0

    def probe_health(self):
        self.calls += 1
        return True

    def queue_position(self, message_id):
        return 0

    def estimate_wait(self, message_id):
        return 0.0


def _http_boundary_cases(session_id: str):
    return [
        ("post", "/api/v1/sessions", {"json": {}}),
        ("get", "/api/v1/intel/tools", {}),
        ("post", "/api/v1/intel/tools/echo/invoke", {"json": {"args": "hi"}}),
        ("get", "/api/v1/intel/status", {}),
        ("get", f"/api/v1/intel/sessions/{session_id}/snapshot", {}),
    ]


def test_named_http_routes_reject_before_collaborator_use_and_keep_valid_behavior():
    store = CountingStore()
    tools = CountingToolService()
    inference = CountingInference()
    app = create_app(
        services={
            "session": store,
            "tool": tools,
            "inference": inference,
        }
    )

    with TestClient(app) as client:
        store.create_session("known")
        store.reset_counts()
        for method, url, kwargs in _http_boundary_cases("known"):
            response = client.request(method, url, **kwargs)
            assert response.status_code == 401
            assert response.json() == {"detail": "Missing or invalid token"}
        assert store.reads == 0
        assert store.writes == 0
        assert tools.calls == 0
        assert inference.calls == 0

        created = client.post("/api/v1/sessions", json={}, headers=AUTH)
        assert created.status_code == 201
        session_id = created.json()["session_id"]

        assert client.get("/api/v1/intel/tools", headers=AUTH).status_code == 200
        invoked = client.post(
            "/api/v1/intel/tools/echo/invoke",
            json={"args": "hi"},
            headers=AUTH,
        )
        assert invoked.status_code == 200
        assert invoked.json()["text"] == "echo:hi"
        assert client.get("/api/v1/intel/status", headers=AUTH).status_code == 200
        snapshot = client.get(
            f"/api/v1/intel/sessions/{session_id}/snapshot",
            headers=AUTH,
        )
        assert snapshot.status_code == 200
        assert snapshot.json()["session_id"] == session_id

    store.close()


@pytest.mark.parametrize("query", ["", "?token=wrong"])
def test_ws_rejects_invalid_query_token_before_snapshot_or_store_read(query, monkeypatch):
    store = CountingStore()
    store.create_session("known")
    store.reset_counts()
    app = create_app(services={"session": store, "inference": CountingInference()})
    snapshot_calls = 0

    def fail_if_snapshotted(*args, **kwargs):
        nonlocal snapshot_calls
        snapshot_calls += 1
        raise AssertionError("snapshot must not be built for an invalid socket")

    monkeypatch.setattr("app.api.v1.ws.build_snapshot", fail_if_snapshotted)

    with (
        TestClient(app) as client,
        pytest.raises(WebSocketDisconnect) as exc,
        client.websocket_connect(f"/api/v1/ws/sessions/known{query}"),
    ):
        pass

    assert exc.value.code == 1008
    assert store.reads == 0
    assert snapshot_calls == 0
    store.close()


def test_ws_valid_query_token_receives_normal_snapshot():
    store = CountingStore()
    store.create_session("known")
    app = create_app(services={"session": store, "inference": CountingInference()})

    with (
        TestClient(app) as client,
        client.websocket_connect("/api/v1/ws/sessions/known?token=dev") as ws,
    ):
        snapshot = ws.receive_json()

    assert snapshot["type"] == "snapshot"
    assert snapshot["session_id"] == "known"
    store.close()
