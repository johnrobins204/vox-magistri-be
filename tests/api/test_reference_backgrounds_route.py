"""Read-only backgrounds reference route and service wiring."""

from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.backgrounds import load_backgrounds

URL = "/api/v1/reference/backgrounds"


def test_backgrounds_route_returns_typed_catalog(client):
    response = client.get(URL)

    assert response.status_code == 200
    assert response.json() == {"backgrounds": [item.model_dump() for item in load_backgrounds()]}


def test_services_reference_and_tool_context_include_backgrounds(client):
    services = client.app.state.services

    assert len(services["reference"]["backgrounds"]) == 58
    assert services["tool"].default_context["reference"] is services["reference"]


def test_backgrounds_route_is_read_only(client):
    assert client.post(URL, json={}).status_code == 405
    assert client.put(URL, json={}).status_code == 405


def test_missing_background_catalog_returns_503():
    app = create_app(services={"reference": {}})

    with TestClient(app) as client:
        response = client.get(URL)

    assert response.status_code == 503
    assert response.json() == {"detail": "Reference data unavailable"}


def test_empty_background_catalog_returns_200():
    app = create_app(services={"reference": {"backgrounds": []}})

    with TestClient(app) as client:
        response = client.get(URL)

    assert response.status_code == 200
    assert response.json() == {"backgrounds": []}
