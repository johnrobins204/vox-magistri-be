"""Read-only backgrounds reference route and service wiring."""

from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.backgrounds import load_backgrounds
from app.reference.catalogs import CatalogPage, CatalogRuntime

URL = "/api/v1/reference/backgrounds"


class _StubRuntime(CatalogRuntime):
    def __init__(self, datasets: dict[str, list]):
        self._datasets = datasets

    def page(self, dataset: str, page: int = 1, page_size: int = 50) -> CatalogPage:
        items = self._datasets[dataset]
        return CatalogPage(
            dataset=dataset,
            page=page,
            page_size=page_size,
            total=len(items),
            next_page=None,
            entries=items,
        )


def test_backgrounds_route_returns_typed_catalog(client):
    expected = [item.model_dump() for item in load_backgrounds()]
    response = client.get(f"{URL}?page_size=200")

    assert response.status_code == 200
    assert response.json() == {
        "dataset": "backgrounds",
        "page": 1,
        "page_size": 200,
        "total": len(expected),
        "next_page": None,
        "entries": expected,
    }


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
    assert response.json() == {"detail": "Reference catalog unavailable"}


def test_empty_background_catalog_returns_200():
    app = create_app(services={"reference": _StubRuntime({"backgrounds": []})})

    with TestClient(app) as client:
        response = client.get(URL)

    assert response.status_code == 200
    assert response.json() == {
        "dataset": "backgrounds",
        "page": 1,
        "page_size": 50,
        "total": 0,
        "next_page": None,
        "entries": [],
    }
