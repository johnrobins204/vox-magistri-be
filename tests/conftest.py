import asyncio
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from app.factory import create_app
from app.repos import SqliteSessionStore, make_default_repos
from app.services.build_services import build_services
from app.services.tool_service import ToolService
from tests.fixtures.random_helpers import ScriptedRng
from tests.fixtures.session_helpers import make_stub_service, record_chat


@pytest.fixture
def app():
    repos = make_default_repos()
    repos["session"]._conn = repos["session"]._db.conn
    services = build_services(repos, enable_tool_discovery=False)
    return create_app(services=services)


@pytest.fixture
def client(app):
    with TestClient(app) as c:
        yield c


@pytest.fixture
def stub_svc(monkeypatch):
    svc = make_stub_service()
    monkeypatch.setattr(svc._client, "chat", lambda messages, **kw: "stub reply")
    monkeypatch.setattr(
        svc._client, "chat_stream", lambda messages, **kw: iter(["stub reply"])
    )
    yield svc
    asyncio.run(svc.shutdown())


@pytest.fixture
def session_store():
    store = SqliteSessionStore(":memory:")
    store._conn = store._db.conn
    close = store.close
    store.close = lambda: None
    yield store
    close()


@pytest.fixture
def stub_client(stub_svc, session_store):
    app = create_app(services={"inference": stub_svc, "session": session_store})
    with TestClient(app) as c:
        yield c


@pytest.fixture
def stub_service_factory():
    services = []

    def make(**settings_kwargs):
        service = make_stub_service(**settings_kwargs)
        services.append(service)
        return service

    yield make
    for service in services:
        asyncio.run(service.shutdown())


@pytest.fixture
def slash_env(monkeypatch):
    tools = ToolService(discover_on_init=True, default_context={"rng": ScriptedRng([3, 4])})
    service = make_stub_service(tool_service=tools, queue_maxsize=8)
    tools.default_context["inference"] = service
    calls = record_chat(service, monkeypatch, reply_text="stub reply")
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    app = create_app(services={"inference": service, "session": store, "tool": tools})
    with TestClient(app) as client:
        yield SimpleNamespace(
            ts=tools,
            svc=service,
            store=store,
            client=client,
            chat_calls=calls,
        )
    asyncio.run(service.shutdown())
    store.close()
