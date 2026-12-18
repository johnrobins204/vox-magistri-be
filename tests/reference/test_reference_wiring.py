"""SPEC-0088 WP-3: production catalog and API wiring."""

import asyncio
import inspect
import json

import pytest
from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.catalogs import CATALOG_DATASETS, CatalogListAdapter, CatalogRuntime
from app.repos import make_default_repos
from app.services.build_services import build_services

pytestmark = pytest.mark.regression


def _build():
    return build_services(make_default_repos(), enable_tool_discovery=False)


def test_run_03_services_register_all_twelve_typed_lazy_adapters():
    services = _build()
    try:
        assert set(services["reference"]) == CATALOG_DATASETS
        assert all(
            isinstance(services["reference"][dataset], CatalogListAdapter)
            for dataset in CATALOG_DATASETS
        )
        assert services["tool"].default_context["reference"] is services["reference"]
        assert "reference_narratives" in services
        assert "reference_narratives" not in services["tool"].default_context
    finally:
        asyncio.run(services["inference"].shutdown())


def test_run_03_existing_python_consumers_keep_list_iteration():
    services = _build()
    try:
        assert isinstance(services["reference"]["species"][0].name, str)
        assert isinstance(services["reference"]["classes"], CatalogListAdapter)
        assert len(list(services["reference"]["weapons"])[:1]) == 1
        assert any(item.name for item in services["reference"]["rules"])
        assert any(item.name for item in services["reference"]["creatures"])
        assert any(item.name for item in services["reference"]["backgrounds"])
    finally:
        asyncio.run(services["inference"].shutdown())


def test_api_01_every_dataset_route_returns_the_typed_paged_envelope(client):
    for dataset in CATALOG_DATASETS:
        response = client.get(f"/api/v1/reference/{dataset}?page=1&page_size=2")

        assert response.status_code == 200, response.text
        body = response.json()
        assert set(body) == {"dataset", "page", "page_size", "total", "next_page", "entries"}
        assert body["dataset"] == dataset
        assert body["page"] == 1
        assert len(body["entries"]) <= 2


def test_api_02_inventory_and_reconciliation_routes_are_sanitized(client):
    inventory = client.get("/api/v1/reference/inventory")
    reconciliation = client.get("/api/v1/reference/reconciliation")

    assert inventory.status_code == 200
    assert {item["dataset"] for item in inventory.json()["datasets"]} == CATALOG_DATASETS
    assert inventory.json()["total_output_count"] > 0
    assert reconciliation.status_code == 200
    assert reconciliation.json()["status"] == "reconciled"
    serialized = json.dumps([inventory.json(), reconciliation.json()])
    assert "api.open5e.com" not in serialized
    assert "app/reference" not in serialized
    assert "/home/" not in serialized


def test_api_01_invalid_generated_record_returns_actionable_503(tmp_path, caplog):
    from tests.reference.test_catalog_runtime import _write_runtime

    root = _write_runtime(tmp_path, {"conditions": ["not-json"]})
    reference = CatalogRuntime.from_directory(root)
    app = create_app(services={"reference": reference})

    with TestClient(app) as test_client:
        response = test_client.get("/api/v1/reference/conditions")

    assert response.status_code == 503
    assert "conditions" in response.json()["detail"]
    assert "malformed_json" in response.json()["detail"]
    assert "test_" not in response.json()["detail"]
    assert any("catalog" in record.message.lower() for record in caplog.records)


def test_api_01_missing_reference_service_returns_503():
    app = create_app(services={})

    with TestClient(app) as test_client:
        response = test_client.get("/api/v1/reference/conditions")

    assert response.status_code == 503
    assert "unavailable" in response.json()["detail"].lower()


# NAR-ISO-01
def test_narrative_service_does_not_cross_into_inference_or_monster_consumers():
    import app.intelligence.adjudication as adjudication
    import app.intelligence.tools.monster as monster
    import app.services.build_services as build_services_module

    for module in (adjudication, monster):
        source = inspect.getsource(module)
        assert "creature_narratives" not in source
        assert "reference_narratives" not in source

    services_source = inspect.getsource(build_services_module)
    assert 'tool_service.default_context["reference_narratives"]' not in services_source


def test_creature_pages_remain_byte_shape_stable(client):
    response = client.get("/api/v1/reference/creatures?page=1&page_size=2")

    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"dataset", "page", "page_size", "total", "next_page", "entries"}
    assert all("narrative" not in entry and "messages" not in entry for entry in body["entries"])
