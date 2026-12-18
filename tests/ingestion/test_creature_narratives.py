"""Tests for audited creature narrative artifact generation (SPEC-0090 WP-1)."""

import hashlib
import json
from pathlib import Path

import pytest

from scripts.build_creature_narratives import build_creature_narratives


def _source(
    creature: str,
    *,
    audit: dict[str, list[str]] | None = None,
    response: str = "A watchful creature moves through the reeds.",
) -> dict:
    return {
        "model": "test-model",
        "template": "compendium_v1",
        "creature": creature,
        "attempts": 1,
        "messages": [
            {"role": "system", "content": "Stored prompt, not executable."},
            {"role": "user", "content": f"Describe {creature}."},
        ],
        "audit": audit
        or {
            "forbidden_hits": [],
            "second_person_hits": [],
            "mechanics_leaks": [],
        },
        "response": response,
    }


def _write_source(root: Path, source_key: str, value: dict) -> None:
    path = root / f"{source_key}_compendium_v1.json"
    path.write_text(json.dumps(value), encoding="utf-8")


def _write_catalog(root: Path, rows: list[dict]) -> Path:
    path = root / "creatures.jsonl"
    path.write_text(
        "\n".join(json.dumps(row, sort_keys=True) for row in rows) + "\n",
        encoding="utf-8",
    )
    return path


def _build(tmp_path: Path, catalog_rows: list[dict]):
    source_dir = tmp_path / "outputs"
    source_dir.mkdir()
    artifact = tmp_path / "reference" / "creature_narratives.jsonl"
    index = tmp_path / "reference" / "_creature-narratives-index.json"
    catalog = _write_catalog(tmp_path, catalog_rows)
    return source_dir, catalog, artifact, index


def _index(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _records(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


# NAR-GEN-01
def test_clean_source_builds_compact_linked_record_and_index(tmp_path: Path):
    source_dir, catalog, artifact, index = _build(
        tmp_path,
        [
            {
                "id": "marsh-lurker",
                "name": "Marsh Lurker",
                "source_key": "test_marsh-lurker",
                "source": "Test Bestiary",
                "document_key": "test",
                "document_version": "1",
                "publisher": "Test Publisher",
            }
        ],
    )
    _write_source(source_dir, "test_marsh-lurker", _source("Marsh Lurker"))

    build_creature_narratives(source_dir, catalog, artifact, index)

    line = artifact.read_bytes().splitlines()[0]
    record = json.loads(line)
    manifest = _index(index)
    item = manifest["items"][0]
    assert record == {
        "audit": {
            "forbidden_hits": [],
            "mechanics_leaks": [],
            "second_person_hits": [],
        },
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
        "template": "compendium_v1",
    }
    assert (
        line
        == json.dumps(record, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
    )
    assert item["state"] == "clean"
    assert item["line"] == 1
    assert item["line_sha256"] == hashlib.sha256(line).hexdigest()
    assert item["source_key"] == "test_marsh-lurker"
    assert manifest["jsonl_sha256"] == hashlib.sha256(artifact.read_bytes()).hexdigest()


# NAR-GEN-02
@pytest.mark.parametrize("audit_field", ["forbidden_hits", "second_person_hits", "mechanics_leaks"])
def test_flagged_source_preserves_audit_evidence_without_narrative(
    tmp_path: Path, audit_field: str
):
    source_dir, catalog, artifact, index = _build(
        tmp_path, [{"id": "flagged", "name": "Flagged", "source_key": "test_flagged"}]
    )
    audit = {
        "forbidden_hits": [],
        "second_person_hits": [],
        "mechanics_leaks": [],
    }
    audit[audit_field] = ["evidence"]
    _write_source(source_dir, "test_flagged", _source("Flagged", audit=audit))

    build_creature_narratives(source_dir, catalog, artifact, index)

    assert artifact.read_bytes() == b""
    item = _index(index)["items"][0]
    assert item["state"] == "needs_review"
    assert item["evidence"] == audit
    assert item["reason"] == "audit_hits"
    assert "narrative" not in item
    assert "messages" not in item


# NAR-GEN-03
def test_missing_and_ambiguous_catalog_mappings_are_unavailable(tmp_path: Path):
    source_dir, catalog, artifact, index = _build(
        tmp_path,
        [
            {"id": "duplicate-1", "name": "Duplicate", "source_key": "doc_duplicate-1"},
            {"id": "duplicate-2", "name": "Duplicate", "source_key": "doc_duplicate-2"},
            {"id": "missing-source", "name": "Missing Source", "source_key": "doc_missing"},
        ],
    )
    _write_source(source_dir, "wrong_duplicate", _source("Duplicate"))

    build_creature_narratives(source_dir, catalog, artifact, index)

    items = _index(index)["items"]
    assert all(item["state"] == "unavailable" for item in items)
    assert sum(item["reason"] == "ambiguous_creature_name" for item in items) == 1
    assert sum(item["reason"] == "missing_narrative_source" for item in items) == 3
    assert artifact.read_bytes() == b""


# NAR-GEN-04
def test_generation_is_byte_stable_and_malformed_source_does_not_replace_outputs(
    tmp_path: Path,
):
    source_dir, catalog, artifact, index = _build(
        tmp_path, [{"id": "stable", "name": "Stable", "source_key": "doc_stable"}]
    )
    _write_source(source_dir, "doc_stable", _source("Stable"))
    build_creature_narratives(source_dir, catalog, artifact, index)
    first = (artifact.read_bytes(), index.read_bytes())

    build_creature_narratives(source_dir, catalog, artifact, index)
    assert (artifact.read_bytes(), index.read_bytes()) == first

    invalid_sources = [
        '{"model": 42}',
        "{broken json",
        json.dumps(
            {
                **_source("Stable"),
                "audit": {
                    "forbidden_hits": [],
                    "second_person_hits": [],
                },
            }
        ),
    ]
    for invalid_source in invalid_sources:
        (source_dir / "doc_stable_compendium_v1.json").write_text(invalid_source, encoding="utf-8")
        with pytest.raises(ValueError, match="doc_stable_compendium_v1.json"):
            build_creature_narratives(source_dir, catalog, artifact, index)
        assert (artifact.read_bytes(), index.read_bytes()) == first


# NAR-GEN-05
def test_generation_is_limited_to_narrative_artifacts(tmp_path: Path):
    source_dir, catalog, artifact, index = _build(
        tmp_path, [{"id": "isolated", "name": "Isolated", "source_key": "doc_isolated"}]
    )
    mechanics = tmp_path / "reference" / "creatures.jsonl"
    mechanics.parent.mkdir()
    mechanics.write_text(catalog.read_text(encoding="utf-8"), encoding="utf-8")
    prompt_dir = tmp_path / "app" / "intelligence" / "prompts"
    prompt_dir.mkdir(parents=True)
    prompt_file = prompt_dir / "facade.py"
    prompt_file.write_text("# unchanged\n", encoding="utf-8")
    before = {
        catalog: catalog.read_bytes(),
        mechanics: mechanics.read_bytes(),
        prompt_file: prompt_file.read_bytes(),
    }
    _write_source(source_dir, "doc_isolated", _source("Isolated"))

    build_creature_narratives(source_dir, catalog, artifact, index)

    assert _records(artifact)[0]["id"] == "isolated"
    assert all(path.read_bytes() == original for path, original in before.items())
