import json
import logging

import pytest
from pydantic import ValidationError

from app.reference.classes import (
    CLASSES_PATH,
    ClassCatalogEntry,
    ClassFact,
    load_classes,
    validate_classes_catalog,
)

LOGGER_NAME = "app.reference.classes"
EXPECTED_IDS = {
    "barbarian",
    "bard",
    "champion",
    "circle-of-the-land",
    "cleric",
    "college-of-lore",
    "draconic-sorcery",
    "druid",
    "evoker",
    "fiend-patron",
    "fighter",
    "hunter",
    "life-domain",
    "monk",
    "oath-of-devotion",
    "paladin",
    "path-of-the-berserker",
    "ranger",
    "rogue",
    "sorcerer",
    "thief",
    "warlock",
    "warrior-of-the-open-hand",
    "wizard",
}


def _fact(kind="feature", value="Feature", level=1):
    return {"kind": kind, "value": value, "level": level}


def _entry(entry_id="fighter", parent_id=None, facts=None, **overrides):
    entry = {
        "id": entry_id,
        "name": entry_id.title(),
        "edition": "5.5e",
        "source": "System Reference Document 5.2.1",
        "publisher": "Wizards of the Coast",
        "third_party": False,
        "source_key": f"srd-2024_{entry_id}",
        "parent_id": parent_id,
        "facts": facts or [_fact("hit_die", "D10", None), _fact()],
    }
    entry.update(overrides)
    return entry


def _write(tmp_path, data, name="classes.json"):
    path = tmp_path / name
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _warnings(caplog):
    return [
        record
        for record in caplog.records
        if record.name == LOGGER_NAME and record.levelno == logging.WARNING
    ]


def test_committed_catalog_passes_strict_validation_and_loads_without_warnings(caplog):
    with caplog.at_level(logging.WARNING, logger=LOGGER_NAME):
        catalog = validate_classes_catalog()
        loaded = load_classes()

    assert CLASSES_PATH.exists()
    assert len(catalog) == len(loaded) == 24
    assert {entry.id for entry in catalog} == EXPECTED_IDS
    assert all(isinstance(entry, ClassCatalogEntry) for entry in catalog)
    assert {entry.id for entry in catalog if entry.parent_id is None} == {
        "barbarian",
        "bard",
        "cleric",
        "druid",
        "fighter",
        "monk",
        "paladin",
        "ranger",
        "rogue",
        "sorcerer",
        "warlock",
        "wizard",
    }
    assert _warnings(caplog) == []


@pytest.mark.parametrize(
    ("content", "reason"),
    [
        ("[{not json", "invalid_json"),
        ('{"classes": []}', "not_list"),
    ],
)
def test_invalid_dataset_returns_empty_with_diagnostic(tmp_path, caplog, content, reason):
    path = tmp_path / "bad.json"
    path.write_text(content, encoding="utf-8")

    with caplog.at_level(logging.WARNING, logger=LOGGER_NAME):
        assert load_classes(path) == []

    records = _warnings(caplog)
    assert len(records) == 1
    assert records[0].reason == reason


def test_missing_and_unreadable_dataset_return_empty_with_diagnostics(tmp_path, caplog):
    directory = tmp_path / "directory.json"
    directory.mkdir()

    with caplog.at_level(logging.WARNING, logger=LOGGER_NAME):
        assert load_classes(tmp_path / "missing.json") == []
        assert load_classes(directory) == []

    assert [record.reason for record in _warnings(caplog)] == ["missing", "unreadable"]


@pytest.mark.parametrize("level", [0, 21])
def test_feature_fact_rejects_levels_outside_srd_range(level):
    with pytest.raises(ValidationError):
        ClassFact(kind="feature", value="Feature", level=level)


def test_class_catalog_rejects_third_party_entries():
    with pytest.raises(ValidationError):
        ClassCatalogEntry.model_validate(_entry("fighter", third_party=True))


def test_runtime_drops_invalid_duplicate_and_orphan_entries(tmp_path, caplog):
    path = _write(
        tmp_path,
        [
            _entry("fighter"),
            _entry("champion", "fighter", [_fact()]),
            _entry("orphan", "missing", [_fact()]),
            _entry("wrong-edition", facts=[_fact()], edition="5e"),
            _entry("fighter"),
        ],
    )

    with caplog.at_level(logging.WARNING, logger=LOGGER_NAME):
        catalog = load_classes(path)

    assert [entry.id for entry in catalog] == ["fighter", "champion"]
    assert {record.reason for record in _warnings(caplog)} == {
        "invalid",
        "duplicate_id",
        "invalid_parent",
    }


@pytest.mark.parametrize(
    "entries",
    [
        [_entry("fighter"), _entry("fighter")],
        [_entry("fighter"), _entry("orphan", "missing", [_fact()])],
        [_entry("fighter", edition="5e")],
        [_entry("fighter", facts=[_fact("hit_die", "D10", None)])],
        [_entry("fighter", facts=[_fact("unknown", "Value", 1)])],
        [_entry("fighter", facts=[_fact(level=21)])],
        [_entry("fighter", third_party=True)],
    ],
)
def test_strict_catalog_validation_rejects_bad_entries_and_relationships(tmp_path, entries):
    path = _write(tmp_path, entries)

    with pytest.raises(ValueError, match=".+"):
        validate_classes_catalog(path)
