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
