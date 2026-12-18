"""SPEC-0088 GEN-02: retained-document attribution and license obligations."""

import json
from pathlib import Path

import pytest

from scripts.ingestion import attribution, config, open5e

CC = "Creative Commons Attribution 4.0"
OGL = "OPEN GAME LICENSE Version 1.0a"


def _document(key: str, licenses: list[str]) -> dict:
    return {
        "key": key,
        "name": key,
        "display_name": key.title(),
        "publisher": {"name": "Fixture Publisher", "key": "fixture"},
        "gamesystem": {"name": "5e", "key": "5e"},
        "permalink": f"https://example.invalid/{key}",
        "version": "1.0",
        "licenses": [{"name": name, "key": name.lower().replace(" ", "-")} for name in licenses],
    }


def _snapshot(tmp_path: Path, documents: list[dict], retained: str = "licensed") -> Path:
    snapshot = tmp_path / "snapshot"
    snapshot.mkdir()
    (snapshot / config.DOCUMENTS_FILE).write_text(json.dumps(documents), encoding="utf-8")
    for dataset in config.DATASETS:
        rows = [
            {
                "key": f"{dataset}-kept",
                "name": f"{dataset} kept",
                "document": retained,
                "unknown": {"nested": [1, None, {"x": "y"}]},
            }
        ]
        (snapshot / f"{dataset}.json").write_text(json.dumps(rows), encoding="utf-8")
    return snapshot


def test_t21_every_retained_document_occurs_once_with_all_license_names(tmp_path):
    documents = {
        "licensed": _document("licensed", [CC, OGL]),
    }
    output = tmp_path / "attribution.md"

    text = attribution.write_attribution(documents, ["licensed", "licensed"], output)

    assert text == output.read_text(encoding="utf-8")
    assert text.count("<!-- document: licensed -->") == 1
    assert f"- License: {CC}; {OGL}" in text


def test_t22_unrepresentable_license_is_rejected_and_not_attributed(tmp_path):
    documents = [
        _document("licensed", [CC]),
        _document("other", ["Unmodelled private license"]),
    ]
    snapshot = _snapshot(tmp_path, documents, retained="other")
    output = tmp_path / "output"

    open5e.generate_catalog(snapshot, output)

    rejections = json.loads((output / config.REJECTIONS_FILE).read_text())["rejections"]
    assert len(rejections) == len(config.DATASETS)
    assert {item["category"] for item in rejections} == {"licensing"}
    assert "other" not in (output / config.ATTRIBUTION_FILE).read_text()


def test_t22_missing_ogl_obligation_fails_before_replacing_output(tmp_path, monkeypatch):
    documents = [_document("ogl", [OGL])]
    snapshot = _snapshot(tmp_path, documents, retained="ogl")
    output = tmp_path / "output"
    output.mkdir()
    sentinel = output / "sentinel.txt"
    sentinel.write_text("unchanged", encoding="utf-8")
    monkeypatch.setattr(config, "OGL_LICENSE_SOURCE", tmp_path / "missing-OGL.txt")

    with pytest.raises(FileNotFoundError, match="ogl"):
        open5e.generate_catalog(snapshot, output)

    assert sentinel.read_text(encoding="utf-8") == "unchanged"
    assert not (output / config.CATALOG_MANIFEST_FILE).exists()


def test_t22_ogl_text_is_copied_and_generation_is_byte_deterministic(tmp_path, monkeypatch):
    documents = [_document("ogl", [OGL])]
    snapshot = _snapshot(tmp_path, documents, retained="ogl")
    source = tmp_path / "OGL.txt"
    source.write_text("OGL fixture\n", encoding="utf-8")
    monkeypatch.setattr(config, "OGL_LICENSE_SOURCE", source)

    first = tmp_path / "first"
    second = tmp_path / "second"
    open5e.generate_catalog(snapshot, first)
    open5e.generate_catalog(snapshot, second)

    assert (first / config.OGL_COPY_FILE).read_bytes() == source.read_bytes()
    for name in (
        *(f"{dataset}.jsonl" for dataset in config.DATASETS),
        config.CATALOG_MANIFEST_FILE,
        config.REJECTIONS_FILE,
        config.RECONCILIATION_FILE,
        config.ATTRIBUTION_FILE,
        config.OGL_COPY_FILE,
    ):
        assert (first / name).read_bytes() == (second / name).read_bytes()


def test_t21_attribution_only_names_documents_with_retained_records(tmp_path):
    documents = [_document("used", [CC]), _document("orphan", [CC])]
    snapshot = _snapshot(tmp_path, documents, retained="used")
    output = tmp_path / "output"

    open5e.generate_catalog(snapshot, output)

    text = (output / config.ATTRIBUTION_FILE).read_text(encoding="utf-8")
    assert "## Used" in text
    assert "## Orphan" not in text
