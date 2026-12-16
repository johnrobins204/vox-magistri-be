def test_mutation_openapi_has_one_post_union_operation(client):
    spec = client.get("/openapi.json").json()
    path = spec["paths"]["/api/v1/sessions/{session_id}/mutations"]

    assert set(path).issuperset({"post", "get"})
    assert "post" in path
    assert "patch" not in path
    assert "put" not in path

    operation = path["post"]
    body_schema = operation["requestBody"]["content"]["application/json"]["schema"]
    assert "$ref" in body_schema or "oneOf" in body_schema


def test_turn_openapi_closed_request_and_only_lifecycle_route(client):
    spec = client.get("/openapi.json").json()
    assert "/api/v1/sessions/{session_id}/turn" not in spec["paths"]
    workflow = spec["paths"]["/api/v1/sessions/{session_id}/turn-workflow"]["post"]
    body_schema = workflow["requestBody"]["content"]["application/json"]["schema"]
    assert "$ref" in body_schema or "oneOf" in body_schema

    economy_paths = [
        path
        for path in spec["paths"]
        if "economy" in path or "action-plan" in path or "turn-plan" in path
    ]
    assert economy_paths == []


def test_character_openapi_matches_checked_in_contract(client):
    import json

    runtime = client.get("/openapi.json").json()
    with open("docs/api/openapi.json", encoding="utf-8") as handle:
        checked_in = json.load(handle)

    for path in ("/api/v1/characters", "/api/v1/characters/{character_id}"):
        assert runtime["paths"][path] == checked_in["paths"][path]
    for schema in ("CharacterResp", "CharacterListResp"):
        assert (
            runtime["components"]["schemas"][schema] == checked_in["components"]["schemas"][schema]
        )


def test_openapi_has_no_retired_event_stream_route_or_mime(client):
    spec = client.app.openapi()
    retired_suffix = "/messages/" + "{message_id}" + "/str" + "eam"
    assert not any(path.endswith(retired_suffix) for path in spec["paths"])
    assert "text/" + "event-stream" not in str(spec)
