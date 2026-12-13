def test_affected_pydantic_schemas_match_checked_in_openapi_contract(client):
    import json

    runtime = client.get("/openapi.json").json()
    with open("docs/api/openapi.json", encoding="utf-8") as handle:
        checked_in = json.load(handle)

    affected = (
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
