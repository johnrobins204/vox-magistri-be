"""Tests for Open5e background projection and ingestion."""

import inspect
import json
import shutil
from pathlib import Path

import pytest

from scripts.ingestion import backgrounds, config, core
from scripts.ingestion import open5e as ingest_open5e

ROOT = Path(__file__).resolve().parents[2]


def _document(key: str) -> dict:
    return {
        "key": key,
        "display_name": f"Display {key}",
        "publisher": {"name": f"Publisher {key}"},
        "permalink": f"https://example.invalid/{key}",
        "licenses": [{"name": "CC BY 4.0"}],
    }


def _background(
    name: str,
    document_key: str = "srd-2024",
    *,
    source_key: str | None = None,
) -> dict:
    return {
        "key": source_key or f"{document_key}_{name.lower()}",
        "name": name,
        "desc": f"{name} description",
        "document": _document(document_key),
        "benefits": [
            {
                "name": "Skill Proficiencies",
                "desc": "Insight and Religion",
                "type": "skill_proficiency",
                "crossreferences": {"to": []},
            }
        ],
    }


def test_build_records_projects_backgrounds_and_normalizes_benefits():
    record = backgrounds.build_records([_background("Acolyte")])[0]

    assert record == {
        "id": "acolyte",
        "name": "Acolyte",
        "edition": "5.5e",
        "source": "Display srd-2024",
        "publisher": "Publisher srd-2024",
        "third_party": False,
        "source_key": "srd-2024_acolyte",
        "description": "Acolyte description",
        "benefits": [
            {
                "name": "Skill Proficiencies",
                "description": "Insight and Religion",
                "type": "skill_proficiency",
            }
        ],
    }


def test_build_records_applies_allowlist_and_stable_edition_ids():
    entries = [
        _background("Acolyte", "srd-2014"),
        _background("Acolyte", "srd-2024"),
        _background("Third Party", "third-party"),
    ]

    records = backgrounds.build_records(entries)

    assert {(record["edition"], record["id"]) for record in records} == {
        ("5e", "acolyte-5e"),
        ("5.5e", "acolyte"),
    }


def test_build_records_preserves_reserved_ids_and_rejects_duplicates():
    entry = _background("Acolyte")

    records = backgrounds.build_records(
        [entry],
        reserved={"srd-2024_acolyte": "temple-servant"},
    )
    assert records[0]["id"] == "temple-servant"

    with pytest.raises(ValueError, match=".+"):
        backgrounds.build_records([entry, entry])


def test_build_records_rejects_malformed_benefits():
    entry = _background("Acolyte")
    entry["benefits"] = [{"name": "Incomplete"}]

    with pytest.raises(ValueError, match="benefit"):
        backgrounds.build_records([entry])


def test_ingest_resolves_document_keys_and_is_deterministic(tmp_path):
    snapshot = tmp_path / "snapshot"
    snapshot.mkdir()
    document = _document("srd-2024")
    entry = _background("Acolyte")
    entry["document"] = document["key"]
    (snapshot / "backgrounds.json").write_text(json.dumps([entry]), encoding="utf-8")
    (snapshot / "_documents.json").write_text(
        json.dumps([_document(key) for key in config.DOCUMENT_ALLOWLIST["backgrounds"]]),
        encoding="utf-8",
    )

    first = tmp_path / "first" / "backgrounds.json"
    first.parent.mkdir()
    second = tmp_path / "second" / "backgrounds.json"
    second.parent.mkdir()

    assert backgrounds.ingest(snapshot, first) == 1
    assert backgrounds.ingest(snapshot, second) == 1
    assert first.read_bytes() == second.read_bytes()
    assert json.loads(first.read_text(encoding="utf-8"))[0]["source_key"] == "srd-2024_acolyte"


def test_measure_projection_reports_size_by_edition():
    measurement = backgrounds.measure_projection(
        [
            _background("Acolyte", "srd-2014"),
            _background("Sage", "srd-2024"),
        ]
    )

    assert measurement["both"]["entries"] == 2
    assert measurement["srd-2014"]["entries"] == 1
    assert measurement["srd-2024"]["entries"] == 1
    assert measurement["both"]["bytes"] > 0


def test_open5e_dispatches_background_ingestion(monkeypatch, tmp_path):
    calls = []

    def fake_ingest(snapshot_dir, out_path, overlay_path):
        calls.append((snapshot_dir, out_path, overlay_path))
        return 5

    monkeypatch.setattr(backgrounds, "ingest", fake_ingest)
    snapshot = tmp_path / "snapshot"
    output = tmp_path / "reference" / "backgrounds.json"
    overlay = tmp_path / "overlay.json"

    assert ingest_open5e._dispatch_ingest("backgrounds", snapshot, output, overlay) == 5
    assert calls == [(snapshot, output, overlay)]


def test_bg_01_allowlist_covers_every_snapshot_background_document():
    snapshot_dir = ROOT / "dnd_data"
    documents = json.loads((snapshot_dir / "_documents.json").read_text(encoding="utf-8"))
    entries = json.loads((snapshot_dir / "backgrounds.json").read_text(encoding="utf-8"))
    resolved = core.resolve_documents(
        entries, {document["key"]: document for document in documents}
    )

    snapshot_documents = {entry["document"]["key"] for entry in resolved}

    assert set(config.DOCUMENT_ALLOWLIST["backgrounds"]) == snapshot_documents


def test_bg_02_checked_in_snapshot_regenerates_all_background_records(tmp_path):
    snapshot_dir = ROOT / "dnd_data"
    committed_path = ROOT / "app" / "reference" / "backgrounds.json"
    output_path = tmp_path / "backgrounds.json"
    shutil.copyfile(committed_path, output_path)

    count = backgrounds.ingest(snapshot_dir, output_path)
    snapshot = json.loads((snapshot_dir / "backgrounds.json").read_text(encoding="utf-8"))
    committed = json.loads(committed_path.read_text(encoding="utf-8"))
    generated = json.loads(output_path.read_text(encoding="utf-8"))

    assert count == 58
    assert {record["source_key"] for record in generated} == {entry["key"] for entry in snapshot}
    assert committed == generated


def test_bg_03_background_sources_are_supplied_snapshot_only():
    config_source = (ROOT / "scripts" / "ingestion" / "config.py").read_text(encoding="utf-8")
    owner_source = (ROOT / "scripts" / "ingestion" / "backgrounds.py").read_text(encoding="utf-8")
    source = config_source + owner_source

    assert "from_consultant" not in source
    assert "background_full_list" not in source
    assert 'snapshot_dir / "backgrounds.json"' in owner_source
    assert "io._load_documents(snapshot_dir)" in owner_source
    assert tuple(inspect.signature(backgrounds.ingest).parameters) == (
        "snapshot_dir",
        "out_path",
        "overlay_path",
    )
