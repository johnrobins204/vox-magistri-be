import ast
from pathlib import Path

from fastapi.testclient import TestClient

import app.factory as factory
from app.factory import create_app
from tests.fixtures.session_helpers import AUTH


class LifecycleInference:
    def __init__(self, *, model_loaded: bool = True, shutdown_error: bool = False):
        self.model_loaded = model_loaded
        self.shutdown_calls = 0
        self.shutdown_error = shutdown_error
        self.probe_calls = 0

    def probe_health(self) -> bool:
        self.probe_calls += 1
        return self.model_loaded

    def queue_position(self, _message_id) -> int:
        return 0

    def estimate_wait(self, _message_id) -> float:
        return 0.0

    async def shutdown(self) -> None:
        self.shutdown_calls += 1
        if self.shutdown_error:
            raise RuntimeError("shutdown failed")


class LifecycleSessionStore:
    def __init__(self):
        self.close_calls = 0
        self.sessions: set[str] = set()

    def create_session(self, session_id: str, **_kwargs) -> None:
        self.sessions.add(session_id)

    def get_session(self, session_id: str):
        return [] if session_id in self.sessions else None

    def close(self) -> None:
        self.close_calls += 1


class LifecycleToolService:
    def list_tools(self):
        return {"echo": "tests.echo"}

    def list_tool_descriptions(self):
        return {"echo": "Echo a value"}


def test_factory_has_one_fastapi_lifespan_and_no_event_hooks():
    factory_path = Path(factory.__file__)
    source = factory_path.read_text(encoding="utf-8")
    tree = ast.parse(source)

    fastapi_calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "FastAPI"
    ]
    lifespan_keywords = [
        keyword.value
        for call in fastapi_calls
        for keyword in call.keywords
        if keyword.arg == "lifespan"
    ]

    assert len(lifespan_keywords) == 1
    assert isinstance(lifespan_keywords[0], ast.Name)
    assert "on_event" not in source


async def test_lifespan_runs_startup_check_and_shutdown_cleanup(caplog):
    inference = LifecycleInference(model_loaded=True)
    session_store = LifecycleSessionStore()
    app = create_app(services={"inference": inference, "session": session_store})

    with caplog.at_level("INFO", logger="app.factory"):
        async with app.router.lifespan_context(app):
            assert inference.shutdown_calls == 0
            assert session_store.close_calls == 0

    assert inference.shutdown_calls == 1
    assert session_store.close_calls == 1
    assert "App startup: checking services" in caplog.messages
    assert "Inference model loaded" in caplog.messages
    assert "App shutdown: cleaning up services" in caplog.messages


async def test_lifespan_logs_inference_shutdown_failure_and_exits(caplog):
    inference = LifecycleInference(shutdown_error=True)
    session_store = LifecycleSessionStore()
    app = create_app(services={"inference": inference, "session": session_store})

    with caplog.at_level("INFO", logger="app.factory"):
        async with app.router.lifespan_context(app):
            pass

    assert inference.shutdown_calls == 1
    assert session_store.close_calls == 1
    assert "Error shutting down inference service" in caplog.messages


def test_routes_keep_services_available_during_testclient_lifespan():
    inference = LifecycleInference(model_loaded=True)
    session_store = LifecycleSessionStore()
    tools = LifecycleToolService()
    app = create_app(
        services={
            "inference": inference,
            "session": session_store,
            "tool": tools,
        }
    )

    with TestClient(app) as client:
        session = client.post("/api/v1/sessions", headers=AUTH)
        status = client.get("/api/v1/intel/status", headers=AUTH)
        listed_tools = client.get("/api/v1/intel/tools", headers=AUTH)

        assert session.status_code == 201
        session_id = session.json()["session_id"]
        assert session_store.get_session(session_id) == []
        assert status.status_code == 200
        assert status.json()["model_loaded"] is True
        assert listed_tools.status_code == 200
        assert listed_tools.json()["tools"][0]["name"] == "echo"

    assert inference.probe_calls == 1
    assert inference.shutdown_calls == 1
    assert session_store.close_calls == 1
