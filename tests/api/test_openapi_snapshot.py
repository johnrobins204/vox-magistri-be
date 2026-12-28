import json
import os
from pathlib import Path

SNAPSHOT_PATH = Path("docs/api/openapi.json")


def test_openapi_contract_matches_complete_snapshot(client):
    runtime = client.app.openapi()

    if os.environ.get("UPDATE_OPENAPI_SNAPSHOT") == "1":
        SNAPSHOT_PATH.write_text(
            json.dumps(runtime, indent=2) + "\n",
            encoding="utf-8",
        )

    checked_in = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    assert checked_in == runtime


def test_snapshot_has_only_websocket_live_transport_contract(client):
    snapshot = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    retired_suffix = "/messages/" + "{message_id}" + "/str" + "eam"
    assert not any(path.endswith(retired_suffix) for path in snapshot["paths"])
    assert "text/" + "event-stream" not in str(snapshot)


def test_class_openapi_contract_bounds_feature_level_and_excludes_third_party(client):
    schemas = client.app.openapi()["components"]["schemas"]
    feature_level = schemas["ClassFact"]["properties"]["level"]["anyOf"][0]
    third_party = schemas["ClassCatalogEntry"]["properties"]["third_party"]

    assert feature_level["minimum"] == 1
    assert feature_level["maximum"] == 20
    assert third_party == {"type": "boolean", "title": "Third Party"}


def test_creature_narrative_openapi_is_one_typed_get(client):
    runtime = client.app.openapi()
    path = "/api/v1/reference/creatures/{id}/narrative"

    assert set(runtime["paths"][path]) == {"get"}
    operation = runtime["paths"][path]["get"]
    assert (
        "CreatureNarrativeResp"
        in operation["responses"]["200"]["content"]["application/json"]["schema"]["$ref"]
    )
    assert {"200", "404", "422", "503"} <= set(operation["responses"])
    schemas = runtime["components"]["schemas"]
    assert {
        "CreatureNarrativeCleanResp",
        "CreatureNarrativeNeedsReviewResp",
        "CreatureNarrativeUnavailableResp",
    } <= set(schemas)
