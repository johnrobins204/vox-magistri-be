"""Characterization tests for repository helper behavior and ownership."""

import importlib
from datetime import UTC

import pytest

from app.repos.repo_helpers import (
    committed_turn_from_row,
    deepcopy_json,
    entity_from_row,
    message_from_row,
)


@pytest.mark.parametrize("module_name", ["db", "sessions", "messages", "turns", "world"])
def test_repository_modules_import_from_owned_helper_package(module_name: str):
    module = importlib.import_module(f"app.repos.{module_name}")

    assert module.__name__ == f"app.repos.{module_name}"


def test_deepcopy_json_returns_fresh_nested_values():
    original = {"nested": {"items": [{"value": 1}]}}

    copied = deepcopy_json(original)
    repeated = deepcopy_json(original)
    copied["nested"]["items"][0]["value"] = 2

    assert repeated == {"nested": {"items": [{"value": 1}]}}
    assert original == {"nested": {"items": [{"value": 1}]}}
    assert deepcopy_json(None) is None


@pytest.mark.parametrize(("stored_canon", "expected"), [(None, True), (0, False), (1, True)])
def test_message_projection_preserves_shape_and_is_fresh(stored_canon: int | None, expected: bool):
    row = {
        "id": "message-1",
        "client_message_id": "client-1",
        "role": "user",
        "content": "hello",
        "status": "completed",
        "meta": '{"nested":{"values":[1]}}',
        "created_at": "2026-12-01T12:00:00+00:00",
        "updated_at": "2026-12-01T12:00:00",
        "canon": stored_canon,
    }

    first = message_from_row(row)
    second = message_from_row(row)
    first["meta"]["nested"]["values"].append(2)

    assert second["meta"] == {"nested": {"values": [1]}}
    assert second["canon"] is expected
    assert second["created_at"].tzinfo is UTC
    assert second["updated_at"].tzinfo is UTC


@pytest.mark.parametrize(
    ("stored_evidence", "expected"),
    [(None, None), ('{"source":{"id":1}}', {"source": {"id": 1}})],
)
def test_entity_projection_preserves_evidence_and_is_fresh(
    stored_evidence: str | None, expected: dict | None
):
    row = {
        "id": "entity-1",
        "session_id": "session-1",
        "kind": "npc",
        "name": "Ada",
        "aliases": '["A"]',
        "notes": "",
        "status": "canon",
        "evidence": stored_evidence,
        "created_at": "2026-12-01T12:00:00+00:00",
        "updated_at": "2026-12-01T12:00:01+00:00",
    }

    first = entity_from_row(row)
    second = entity_from_row(row)
    first["aliases"].append("changed")
    if first["evidence"] is not None:
        first["evidence"]["source"]["id"] = 2

    assert second["aliases"] == ["A"]
    assert second["evidence"] == expected


def test_committed_turn_projection_is_fresh_and_preserves_timestamp():
    row = {
        "id": "turn-1",
        "session_id": "session-1",
        "draft_id": "draft-1",
        "revision": 2,
        "identity": "commit-1",
        "turn": '{"plan":{"steps":[{"action":"roll"}]}}',
        "committed_at": "2026-12-01T12:00:00+00:00",
    }

    first = committed_turn_from_row(row)
    second = committed_turn_from_row(row)
    first["turn"]["plan"]["steps"][0]["action"] = "changed"

    assert second["turn"] == {"plan": {"steps": [{"action": "roll"}]}}
    assert second["committed_at"].tzinfo is UTC
