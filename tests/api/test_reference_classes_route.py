from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.catalogs import CatalogPage, CatalogRuntime
from tests.fixtures.reference_fixtures import EXPECTED_CLASS_IDS as EXPECTED_IDS

CLASSES_URL = "/api/v1/reference/classes"


class _StubRuntime(CatalogRuntime):
    def __init__(self, datasets: dict[str, list]):
        self._datasets = datasets

    def page(self, dataset: str, page: int = 1, page_size: int = 50) -> CatalogPage:
        items = self._datasets[dataset]
        return CatalogPage.model_construct(
            dataset=dataset,
            page=page,
            page_size=page_size,
            total=len(items),
            next_page=None,
            entries=items,
        )


def test_classes_route_returns_typed_catalog_facts_provenance_and_parent_links(client):
    response = client.get(f"{CLASSES_URL}?page_size=200")

    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"dataset", "entries", "page", "page_size", "total", "next_page"}
    assert body["dataset"] == "classes"
    classes = {entry["id"]: entry for entry in body["entries"]}
    assert set(classes) == EXPECTED_IDS
    fighter = classes["fighter"]
    assert fighter["name"] == "Fighter"
    assert fighter["edition"] == "5.5e"
    assert fighter["source"] == "5e 2024 Rules"
    assert fighter["publisher"] == "Wizards of the Coast"
    assert fighter["third_party"] is False
    assert fighter["source_key"] == "srd-2024_fighter"
    assert fighter["parent_id"] is None
    assert fighter["hit_dice"] == "D10"
    assert fighter["facts"] == []
    assert any(
        f["name"] == "Fighting Style"
        and any(g["level"] == 1 for g in f["gained_at"])
        for f in fighter["features"]
    )
    assert classes["champion"]["subclass_of"] == {"key": "srd-2024_fighter", "name": "Fighter"}


def test_classes_route_is_read_only(client):
    for method in ("POST", "PUT", "PATCH", "DELETE"):
        assert client.request(method, CLASSES_URL, json={}).status_code == 405


def test_unavailable_reference_service_returns_503_detail():
    app = create_app(services={})
    with TestClient(app) as client:
        response = client.get(CLASSES_URL)

    assert response.status_code == 503
    assert response.json() == {"detail": "Reference catalog unavailable"}


def test_empty_classes_catalog_returns_200_with_empty_list():
    app = create_app(services={"reference": _StubRuntime({"classes": []})})
    with TestClient(app) as client:
        response = client.get(CLASSES_URL)

    assert response.status_code == 200
    assert response.json() == {
        "dataset": "classes",
        "page": 1,
        "page_size": 50,
        "total": 0,
        "next_page": None,
        "entries": [],
    }


def test_classes_route_rejects_out_of_contract_reference_facts():
    entry = {
        "id": "fighter",
        "name": "Fighter",
        "edition": "5.5e",
        "source": "System Reference Document 5.2.1",
        "publisher": "Wizards of the Coast",
        "third_party": False,
        "source_key": "srd-2024_fighter",
        "parent_id": None,
        "facts": [
            {"kind": "hit_die", "value": "D10", "level": None},
            {"kind": "feature", "value": "Feature", "level": 21},
        ],
    }
    app = create_app(services={"reference": _StubRuntime({"classes": [entry]})})

    with TestClient(app, raise_server_exceptions=False) as invalid_client:
        response = invalid_client.get(CLASSES_URL)

    assert response.status_code == 500


def test_classes_route_allows_third_party_reference_entries():
    entry = {
        "id": "fighter",
        "name": "Fighter",
        "edition": "5.5e",
        "source": "5e 2024 Rules",
        "publisher": "Wizards of the Coast",
        "third_party": True,
        "source_key": "srd-2024_fighter",
        "parent_id": None,
        "facts": [
            {"kind": "hit_die", "value": "D10", "level": None},
            {"kind": "feature", "value": "Feature", "level": 1},
        ],
    }
    app = create_app(services={"reference": _StubRuntime({"classes": [entry]})})

    with TestClient(app, raise_server_exceptions=False) as valid_client:
        response = valid_client.get(CLASSES_URL)

    assert response.status_code == 200
    assert response.json()["entries"][0]["third_party"] is True
