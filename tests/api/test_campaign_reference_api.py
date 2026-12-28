from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.catalogs import CatalogPage, CatalogRuntime
from app.reference.creatures import Creature
from app.reference.rules import Rule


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


def test_reference_routes_readonly_and_loaded_models():
    rules = [
        Rule.model_validate(
            {
                "id": "test-rule",
                "name": "Test Rule",
                "edition": "5e",
                "source": "srd",
                "publisher": None,
                "third_party": False,
                "source_key": "test-rule",
                "description": "A rule",
            }
        )
    ]
    creature = Creature.model_validate(
        {
            "id": "test-creature",
            "name": "Test Creature",
            "edition": "5e",
            "source": "srd",
            "publisher": None,
            "third_party": False,
            "source_key": "test-creature",
            "cr": 1,
        }
    )
    app = create_app(services={"reference": _StubRuntime({"rules": rules, "creatures": [creature]})})
    with TestClient(app) as c:
        assert c.get("/api/v1/reference/rules").status_code == 200
        assert c.get("/api/v1/reference/rules").json()["entries"][0]["id"] == "test-rule"
        assert c.get("/api/v1/reference/creatures").json()["entries"][0]["id"] == "test-creature"
        assert c.post("/api/v1/reference/rules").status_code == 405


def test_reference_routes_report_missing_catalogs():
    app = create_app(services={})
    with TestClient(app) as c:
        assert c.get("/api/v1/reference/rules").status_code == 503
        assert c.get("/api/v1/reference/creatures").status_code == 503

    empty_app = create_app(services={"reference": _StubRuntime({"rules": [], "creatures": []})})
    with TestClient(empty_app) as c:
        assert c.get("/api/v1/reference/rules").json() == {
            "dataset": "rules",
            "page": 1,
            "page_size": 50,
            "total": 0,
            "next_page": None,
            "entries": [],
        }
        assert c.get("/api/v1/reference/creatures").json() == {
            "dataset": "creatures",
            "page": 1,
            "page_size": 50,
            "total": 0,
            "next_page": None,
            "entries": [],
        }
