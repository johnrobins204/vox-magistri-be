from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.creatures import Creature
from app.reference.rules import Rule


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
    app = create_app(services={"reference": {"rules": rules, "creatures": [creature]}})
    with TestClient(app) as c:
        assert c.get("/api/v1/reference/rules").status_code == 200
        assert c.get("/api/v1/reference/rules").json()["rules"][0]["id"] == "test-rule"
        assert c.get("/api/v1/reference/creatures").json()["creatures"][0]["id"] == "test-creature"
        assert c.post("/api/v1/reference/rules").status_code == 405


def test_reference_routes_report_missing_catalogs():
    app = create_app(services={})
    with TestClient(app) as c:
        assert c.get("/api/v1/reference/rules").status_code == 503
        assert c.get("/api/v1/reference/creatures").status_code == 503

    empty_app = create_app(services={"reference": {"rules": [], "creatures": []}})
    with TestClient(empty_app) as c:
        assert c.get("/api/v1/reference/rules").json() == {"rules": []}
        assert c.get("/api/v1/reference/creatures").json() == {"creatures": []}
