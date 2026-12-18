"""SPEC-0090 WP-2: lazy creature narrative runtime and read endpoint."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.factory import create_app
from app.reference.creature_narratives import (
    CreatureNarrativeRuntime,
    CreatureNarrativeRuntimeError,
)


def _write_runtime(
    root: Path,
    *,
    record: dict | str | None = None,
    state: str = "clean",
) -> CreatureNarrativeRuntime:
    item = {
        "document_key": "test",
        "document_version": "1",
        "evidence": {
            "forbidden_hits": [],
            "mechanics_leaks": [],
            "second_person_hits": [],
        },
        "id": "marsh-lurker",
        "model": "test-model",
        "name": "Marsh Lurker",
        "publisher": "Test Publisher",
        "reason": None,
        "source": "Test Bestiary",
        "source_file": "test_marsh-lurker_compendium_v1.json",
        "source_key": "test_marsh-lurker",
        "state": state,
        "template": "compendium_v1",
    }
    lines: list[bytes] = []
    if state == "clean":
        value = record or {
            **{key: item[key] for key in ("id", "name")},
            "audit": item["evidence"],
            "document_key": "test",
            "document_version": "1",
            "messages": [
                {"role": "system", "content": "Stored prompt, not executable."},
                {"role": "user", "content": "Describe Marsh Lurker."},
            ],
            "model": "test-model",
            "narrative": "A watchful creature moves through the reeds.",
            "publisher": "Test Publisher",
            "source": "Test Bestiary",
            "source_file": "test_marsh-lurker_compendium_v1.json",
            "source_key": "test_marsh-lurker",
            "template": "compendium_v1",
        }
        line = value.encode() if isinstance(value, str) else json.dumps(value).encode()
        lines.append(line)
        item["line"] = 1
        item["line_sha256"] = hashlib.sha256(line).hexdigest()
    elif state == "needs_review":
        item["evidence"]["mechanics_leaks"] = ["turn"]
        item["reason"] = "audit_hits"
    else:
        item.pop("model")
        item.pop("source_file")
        item.pop("template")
        item["evidence"] = {"source_key": "test_marsh-lurker"}
        item["reason"] = "missing_narrative_source"

    artifact = b"\n".join(lines) + (b"\n" if lines else b"")
    (root / "creature_narratives.jsonl").write_bytes(artifact)
    index = {
        "items": [item],
        "jsonl": "creature_narratives.jsonl",
        "jsonl_sha256": hashlib.sha256(artifact).hexdigest(),
        "record_count": len(lines),
        "schema_version": 1,
    }
    (root / "_creature-narratives-index.json").write_text(json.dumps(index), encoding="utf-8")
    return CreatureNarrativeRuntime.from_directory(root)


def _client(runtime: CreatureNarrativeRuntime, *, debug_enabled: bool = False) -> TestClient:
    return TestClient(
        create_app(
            services={"reference_narratives": runtime},
            debug_enabled=debug_enabled,
        )
    )


# NAR-RUN-01
def test_runtime_validates_metadata_without_parsing_requested_lines(tmp_path: Path):
    runtime = _write_runtime(tmp_path, record="{not-json")

    assert runtime.count == 1
    assert runtime.read("missing") is None
    with pytest.raises(CreatureNarrativeRuntimeError, match="malformed_json"):
        runtime.read("marsh-lurker")


# NAR-API-01
def test_clean_narrative_endpoint_returns_typed_content_and_prompt_evidence(tmp_path: Path):
    with _client(_write_runtime(tmp_path)) as client:
        response = client.get("/api/v1/reference/creatures/marsh-lurker/narrative")

    assert response.status_code == 200
    assert response.json() == {
        "audit": {
            "forbidden_hits": [],
            "mechanics_leaks": [],
            "second_person_hits": [],
        },
        "debug_enabled": False,
        "document_key": "test",
        "document_version": "1",
        "id": "marsh-lurker",
        "messages": [
            {"role": "system", "content": "Stored prompt, not executable."},
            {"role": "user", "content": "Describe Marsh Lurker."},
        ],
        "model": "test-model",
        "name": "Marsh Lurker",
        "narrative": "A watchful creature moves through the reeds.",
        "publisher": "Test Publisher",
        "source": "Test Bestiary",
        "source_file": "test_marsh-lurker_compendium_v1.json",
        "source_key": "test_marsh-lurker",
        "state": "clean",
        "template": "compendium_v1",
    }


def test_checked_in_runtime_is_wired_to_the_dedicated_endpoint(client):
    response = client.get("/api/v1/reference/creatures/aboleth/narrative")

    assert response.status_code == 200
    assert response.json()["id"] == "aboleth"
    assert response.json()["state"] == "clean"
    assert response.json()["narrative"]
    assert response.json()["messages"]


def test_narrative_endpoint_exposes_runtime_debug_state(tmp_path: Path):
    with _client(_write_runtime(tmp_path), debug_enabled=True) as client:
        response = client.get("/api/v1/reference/creatures/marsh-lurker/narrative")

    assert response.status_code == 200
    assert response.json()["debug_enabled"] is True


# NAR-API-02
@pytest.mark.parametrize("state", ["needs_review", "unavailable"])
def test_non_clean_known_states_expose_evidence_without_prose(tmp_path: Path, state: str):
    with _client(_write_runtime(tmp_path, state=state)) as client:
        response = client.get("/api/v1/reference/creatures/marsh-lurker/narrative")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == "marsh-lurker"
    assert body["state"] == state
    assert body["reason"]
    assert body["evidence"]
    assert "narrative" not in body
    assert "messages" not in body


def test_unknown_creature_returns_404(tmp_path: Path):
    with _client(_write_runtime(tmp_path)) as client:
        response = client.get("/api/v1/reference/creatures/not-known/narrative")

    assert response.status_code == 404
    assert response.json() == {"detail": "Creature narrative not found: not-known"}


# NAR-API-03
def test_corrupt_referenced_line_returns_actionable_503_and_one_log(tmp_path: Path, caplog):
    runtime = _write_runtime(tmp_path)
    (tmp_path / "creature_narratives.jsonl").write_bytes(b'{"id":"changed"}\n')

    with _client(runtime) as client:
        response = client.get("/api/v1/reference/creatures/marsh-lurker/narrative")

    assert response.status_code == 503
    assert "line_checksum_mismatch" in response.json()["detail"]
    failures = [
        record for record in caplog.records if record.message == "creature_narrative.read_failed"
    ]
    assert len(failures) == 1


@pytest.mark.parametrize("method", ["post", "put", "patch", "delete"])
def test_narrative_endpoint_has_no_write_route(tmp_path: Path, method: str):
    with _client(_write_runtime(tmp_path)) as client:
        response = getattr(client, method)("/api/v1/reference/creatures/marsh-lurker/narrative")

    assert response.status_code == 405


def test_absent_index_can_be_represented_as_unavailable_runtime(tmp_path: Path):
    runtime = CreatureNarrativeRuntime.from_failure(
        CreatureNarrativeRuntimeError("creature_narrative_index:missing")
    )

    with _client(runtime) as client:
        response = client.get("/api/v1/reference/creatures/marsh-lurker/narrative")

    assert response.status_code == 503
    assert "creature_narrative_index:missing" in response.json()["detail"]
