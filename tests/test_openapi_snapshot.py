import json
import os


def test_classes_route_openapi_contract_matches_snapshot(client):
    runtime = client.app.openapi()
    snapshot_path = "docs/api/openapi.json"
    with open(snapshot_path, encoding="utf-8") as handle:
        checked_in = json.load(handle)

    if os.environ.get("UPDATE_OPENAPI_SNAPSHOT") == "1":
        checked_in["paths"]["/api/v1/reference/classes"] = runtime["paths"][
            "/api/v1/reference/classes"
        ]
        schemas = checked_in["components"]["schemas"]
        for schema_name in ("ClassFact", "ClassCatalogEntry", "ClassesListResp"):
            schemas[schema_name] = runtime["components"]["schemas"][schema_name]
        with open(snapshot_path, "w", encoding="utf-8") as handle:
            json.dump(checked_in, handle, indent=2)
            handle.write("\n")

    with open(snapshot_path, encoding="utf-8") as handle:
        checked_in = json.load(handle)
    assert (
        checked_in["paths"]["/api/v1/reference/classes"]
        == runtime["paths"]["/api/v1/reference/classes"]
    )
    for schema_name in ("ClassFact", "ClassCatalogEntry", "ClassesListResp"):
        assert (
            checked_in["components"]["schemas"][schema_name]
            == runtime["components"]["schemas"][schema_name]
        )


def test_affected_pydantic_schemas_match_checked_in_openapi_contract(client):
    runtime = client.get("/openapi.json").json()
    with open("docs/api/openapi.json", encoding="utf-8") as handle:
        checked_in = json.load(handle)

    affected = (
        "ClassFact",
        "ClassCatalogEntry",
        "ClassesListResp",
        "SessionCreateResp",
        "MessageCreateReq",
        "MessageResp",
        "ToolInvokeResp",
        "IntelligenceStatusResp",
        "SessionSnapshotResp",
    )
    for schema_name in affected:
        assert (
            runtime["components"]["schemas"][schema_name]
            == checked_in["components"]["schemas"][schema_name]
        )
    assert (
        runtime["paths"]["/api/v1/reference/classes"]
        == checked_in["paths"]["/api/v1/reference/classes"]
    )


def test_class_openapi_contract_bounds_feature_level_and_excludes_third_party(client):
    schemas = client.app.openapi()["components"]["schemas"]
    feature_level = schemas["ClassFact"]["properties"]["level"]["anyOf"][0]
    third_party = schemas["ClassCatalogEntry"]["properties"]["third_party"]

    assert feature_level["minimum"] == 1
    assert feature_level["maximum"] == 20
    assert third_party["const"] is False
