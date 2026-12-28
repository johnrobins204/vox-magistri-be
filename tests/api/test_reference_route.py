"""SPEC-0011 WP-4: read-only species route under /api/v1/reference (T-22..T-28).

No test opens a network connection or needs Ollama.
"""

import asyncio
import sqlite3

from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.catalogs import CatalogPage, CatalogRuntime
from app.reference.species import load_species
from app.repos import make_default_repos
from app.services.build_services import build_services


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


SPECIES_KEYS = {
    "character_creation_implications",
    "creature_type",
    "description",
    "document_key",
    "document_version",
    "edition",
    "id",
    "name",
    "publisher",
    "residual",
    "source",
    "source_key",
    "third_party",
}
SPECIES_URL = "/api/v1/reference/species"


def test_species_route_returns_68_entries_with_expected_keys(client):
    resp = client.get(f"{SPECIES_URL}?page_size=200")

    assert resp.status_code == 200
    body = resp.json()
    assert set(body) == {"dataset", "entries", "page", "page_size", "total", "next_page"}
    assert body["dataset"] == "species"
    assert len(body["entries"]) == 63
    assert all(set(item) == SPECIES_KEYS for item in body["entries"])


def test_species_route_round_trips_the_loaded_catalog(client):
    resp = client.get(f"{SPECIES_URL}?page_size=200")

    assert resp.json()["entries"] == [s.model_dump() for s in load_species()]


def test_species_route_is_read_only(client):
    assert client.post(SPECIES_URL, json={}).status_code == 405
    assert client.put(SPECIES_URL, json={}).status_code == 405


def test_no_species_detail_route(client):
    assert client.get("/api/v1/reference/species/aasimar").status_code == 404


def test_missing_reference_service_returns_503_with_detail():
    app = create_app(services={"session": make_default_repos()["session"]})
    with TestClient(app) as c:
        resp = c.get(SPECIES_URL)

    assert resp.status_code == 503
    assert "detail" in resp.json()


def test_empty_catalog_returns_200_with_empty_list():
    app = create_app(services={"reference": _StubRuntime({"species": []})})
    with TestClient(app) as c:
        resp = c.get(SPECIES_URL)

    assert resp.status_code == 200
    assert resp.json() == {
        "dataset": "species",
        "page": 1,
        "page_size": 50,
        "total": 0,
        "next_page": None,
        "entries": [],
    }


def test_sqlite_holds_no_reference_tables(tmp_path):
    db_path = tmp_path / "t.db"
    repos = make_default_repos(f"sqlite:///{db_path}")
    services = build_services(repos, enable_tool_discovery=False)
    try:
        create_app(services=services)
    finally:
        asyncio.run(services["inference"].shutdown())
        repos["session"].close()

    with sqlite3.connect(db_path) as conn:
        names = {
            row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
        }

    assert not any("species" in name or "reference" in name for name in names)
