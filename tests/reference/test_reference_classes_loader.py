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
from tests.fixtures.reference_fixtures import EXPECTED_CLASS_IDS as EXPECTED_IDS

LOGGER_NAME = "app.reference.classes"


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
    assert len(catalog) == len(loaded) == 151
    assert {entry.id for entry in catalog} == EXPECTED_IDS
    assert all(isinstance(entry, ClassCatalogEntry) for entry in catalog)
    roots = {entry.id for entry in catalog if entry.parent_id is None}
    assert roots == {'path-of-the-inner-eye', 'way-of-the-open-hand', 'college-of-echoes', 'circle-of-the-shapeless', 'circle-of-bees', 'oath-of-the-guardian', 'barbarian-2', 'circle-of-sand', 'college-of-lore-2', 'college-of-shadows', 'paladin', 'draconic-bloodline', 'cleric', 'school-of-divining-and-soothsaying', 'college-of-investigation', 'cantrip-adept', 'hungering', 'portal-domain', 'oathless-betrayer', 'monk', 'college-of-lore', 'barbarian', 'fiend-patron', 'bard', 'fighter-2', 'demise-domain', 'ranger-2', 'oath-of-devotion-2', 'cat-burglar', 'radiant-pikeman', 'oath-of-the-elements', 'talented-tactician', 'sapper', 'sorcerer-2', 'spear-of-the-weald', 'circle-of-ash', 'courser-mage', 'circle-of-crystals', 'resonant-body', 'school-of-necrotic-arts', 'gravebinding', 'spore-sorcery', 'path-of-the-juggernaut', 'school-of-liminality', 'gambling-general', 'way-of-the-wildcat', 'mechanist', 'path-of-hellfire', 'chaplain', 'underfoot', 'warlock', 'snake-speaker', 'circle-of-the-many', 'metallurgist', 'oath-of-safeguarding', 'oath-of-justice', 'tunnel-watcher', 'school-of-illusions-and-phantasms', 'old-wood', 'grove-warden', 'way-of-the-still-waters', 'wizard', 'bard-2', 'college-of-the-cat', 'way-of-the-humble-elephant', 'circle-of-the-green', 'thief-2', 'abjurationist', 'arcane-warrior', 'way-of-shadowdancing', 'cold-blooded', 'spellsmith', 'the-fiend', 'rifthopper', 'path-of-the-berserker-2', 'evoker', 'wasteland-strider', 'draconic-sorcery', 'wind-domain', 'wizard-2', 'mercy-domain', 'shadow-domain', 'oath-of-the-hearth', 'animal-lords', 'path-of-booming-magnificence', 'druid-2', 'school-of-abjuring-and-warding', 'rogue-2', 'legionary', 'cleric-2', 'timeblade', 'wyrd-magic', 'fighter', 'marshal', 'path-of-the-herald', 'rogue', 'ancient-dragons', 'oath-of-the-plaguetouched', 'smuggler', 'way-of-concordant-motion', 'paladin-2', 'blood-domain', 'monk-2', 'ranger', 'the-great-elder-thing', 'circle-of-wind', 'path-of-mistwood', 'eldritch-trickster', 'hunt-domain', 'sorcerer', 'serpent-domain', 'beast-trainer', 'the-ancient-fey-court', 'way-of-the-unerring-arrow', 'life-domain-2', 'way-of-the-tipsy-monkey', 'warrior-of-the-open-hand', 'wastelander', 'life-domain', 'college-of-tactics', 'circle-of-the-land-2', 'warlock-2', 'path-of-thorns', 'champion', 'school-of-evocation', 'primordial', 'druid', 'hunter-in-darkness', 'swift-strategist', 'soulspy', 'champion-2', 'wyrdweaver', 'pugilist', 'way-of-the-dragon', 'familiar-master', 'mischief-domain', 'hunter', 'way-of-the-cerulean-spirit', 'dawn-blade', 'storm-domain', 'path-of-the-dragon', 'path-of-the-berserker', 'college-of-sincerity', 'haunted-warden', 'oath-of-devotion', 'college-of-skalds', 'hunter-2', 'thief', 'runechild', 'circle-of-the-land', 'vermin-domain'}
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
    entry = ClassCatalogEntry.model_validate(_entry("fighter", third_party=True))
    assert entry.third_party is True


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
        [_entry("fighter", facts=[_fact("hit_die", "D10", None)])],
        [_entry("fighter", facts=[_fact("unknown", "Value", 1)])],
        [_entry("fighter", facts=[_fact(level=21)])],
    ],
)
def test_strict_catalog_validation_rejects_bad_entries_and_relationships(tmp_path, entries):
    path = _write(tmp_path, entries)

    with pytest.raises(ValueError, match=".+"):
        validate_classes_catalog(path)
