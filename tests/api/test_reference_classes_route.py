from fastapi.testclient import TestClient

from app.factory import create_app

CLASSES_URL = "/api/v1/reference/classes"
EXPECTED_IDS = {
    "barbarian",
    "bard",
    "champion",
    "circle-of-the-land",
    "cleric",
    "college-of-lore",
    "draconic-sorcery",
    "druid",
    "evoker",
    "fiend-patron",
    "fighter",
    "hunter",
    "life-domain",
    "monk",
    "oath-of-devotion",
    "paladin",
    "path-of-the-berserker",
    "ranger",
    "rogue",
    "sorcerer",
    "thief",
    "warlock",
    "warrior-of-the-open-hand",
    "wizard",
}


def test_classes_route_returns_typed_catalog_facts_provenance_and_parent_links(client):
    response = client.get(CLASSES_URL)

    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"classes"}
    classes = {entry["id"]: entry for entry in body["classes"]}
    assert set(classes) == EXPECTED_IDS
    fighter = classes["fighter"]
    assert fighter["name"] == "Fighter"
    assert fighter["edition"] == "5.5e"
    assert fighter["source"] == "System Reference Document 5.2.1"
    assert fighter["publisher"] == "Wizards of the Coast"
    assert fighter["third_party"] is False
    assert fighter["source_key"] == "srd-2024_fighter"
    assert fighter["parent_id"] is None
    assert {"kind": "hit_die", "value": "D10", "level": None} in fighter["facts"]
    assert {"kind": "feature", "value": "Fighting Style", "level": 1} in fighter["facts"]
    assert classes["champion"]["parent_id"] == "fighter"


def test_classes_route_is_read_only(client):
    for method in ("POST", "PUT", "PATCH", "DELETE"):
        assert client.request(method, CLASSES_URL, json={}).status_code == 405


def test_unavailable_reference_service_returns_503_detail():
    app = create_app(services={})
    with TestClient(app) as client:
        response = client.get(CLASSES_URL)

    assert response.status_code == 503
    assert response.json() == {"detail": "Reference data unavailable"}


def test_empty_classes_catalog_returns_200_with_empty_list():
    app = create_app(services={"reference": {"classes": []}})
    with TestClient(app) as client:
        response = client.get(CLASSES_URL)

    assert response.status_code == 200
    assert response.json() == {"classes": []}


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
    app = create_app(services={"reference": {"classes": [entry]}})

    with TestClient(app, raise_server_exceptions=False) as invalid_client:
        response = invalid_client.get(CLASSES_URL)

    assert response.status_code == 500


def test_classes_route_rejects_third_party_reference_entries():
    entry = {
        "id": "fighter",
        "name": "Fighter",
        "edition": "5.5e",
        "source": "System Reference Document 5.2.1",
        "publisher": "Wizards of the Coast",
        "third_party": True,
        "source_key": "srd-2024_fighter",
        "parent_id": None,
        "facts": [
            {"kind": "hit_die", "value": "D10", "level": None},
            {"kind": "feature", "value": "Feature", "level": 1},
        ],
    }
    app = create_app(services={"reference": {"classes": [entry]}})

    with TestClient(app, raise_server_exceptions=False) as invalid_client:
        response = invalid_client.get(CLASSES_URL)

    assert response.status_code == 500
