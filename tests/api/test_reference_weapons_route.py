"""SPEC-0012 WP-4: weapons pilot, wiring and read-only route (T-27..T-31).

No test opens a network connection or needs Ollama.
"""

import asyncio
import logging

from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.loader import load_entries
from app.reference.weapons import WEAPONS_PATH, Weapon
from app.repos import make_default_repos
from app.services.build_services import build_services

WEAPONS_URL = "/api/v1/reference/weapons"
WEAPON_KEYS = {
    "damage_dice",
    "damage_type",
    "distance_unit",
    "document_key",
    "document_version",
    "edition",
    "id",
    "is_improvised",
    "is_simple",
    "long_range",
    "name",
    "properties",
    "publisher",
    "range",
    "residual",
    "source",
    "source_key",
    "third_party",
}


def _raw_count() -> int:
    return sum(1 for line in WEAPONS_PATH.read_text(encoding="utf-8").splitlines() if line.strip())


def test_checked_in_weapons_load_without_warnings(caplog):
    with caplog.at_level(logging.WARNING):
        weapons = load_entries(WEAPONS_PATH, Weapon, "weapons")

    assert len(weapons) == _raw_count()
    assert all(isinstance(w, Weapon) for w in weapons)
    assert not [r for r in caplog.records if r.levelno >= logging.WARNING]


def test_services_reference_holds_the_weapons_catalog():
    services = build_services(make_default_repos(), enable_tool_discovery=False)
    try:
        assert len(services["reference"]["weapons"]) == _raw_count()
        assert services["tool"].default_context["reference"] is services["reference"]
    finally:
        asyncio.run(services["inference"].shutdown())


def test_weapons_route_returns_catalog_with_expected_keys(client):
    resp = client.get(f"{WEAPONS_URL}?page_size=200")

    assert resp.status_code == 200
    body = resp.json()
    assert set(body) == {"dataset", "entries", "page", "page_size", "total", "next_page"}
    assert body["dataset"] == "weapons"
    assert all(set(item) == WEAPON_KEYS for item in body["entries"])
    assert body["entries"] == [
        w.model_dump() for w in load_entries(WEAPONS_PATH, Weapon, "weapons")
    ]


def test_weapons_route_is_read_only(client):
    assert client.post(WEAPONS_URL, json={}).status_code == 405
    assert client.put(WEAPONS_URL, json={}).status_code == 405


def test_missing_weapons_key_returns_503_with_detail():
    app = create_app(services={"reference": {"species": []}})
    with TestClient(app) as c:
        resp = c.get(WEAPONS_URL)

    assert resp.status_code == 503
    assert "detail" in resp.json()
