import json
from pathlib import Path

import pytest

from scripts.ingestion import classes, open5e

ROOT = Path(__file__).resolve().parents[2]
# Independently transcribed from the census tables in class-reference-audit.md.
SOURCE_KEY_BY_SLUG = {
    "barbarian": ("Barbarian", None, "D12", "Rage", 1),
    "bard": ("Bard", None, "D8", "Bardic Inspiration", 1),
    "cleric": ("Cleric", None, "D8", "Divine Order", 1),
    "druid": ("Druid", None, "D8", "Druidic", 1),
    "fighter": ("Fighter", None, "D10", "Fighting Style", 1),
    "monk": ("Monk", None, "D8", "Martial Arts", 1),
    "paladin": ("Paladin", None, "D10", "Lay on Hands", 1),
    "ranger": ("Ranger", None, "D10", "Favored Enemy", 1),
    "rogue": ("Rogue", None, "D8", "Sneak Attack", 1),
    "sorcerer": ("Sorcerer", None, "D6", "Innate Sorcery", 1),
    "warlock": ("Warlock", None, "D8", "Pact Magic", 1),
    "wizard": ("Wizard", None, "D6", "Arcane Recovery", 1),
    "path-of-the-berserker": (
        "Path of the Berserker",
        "barbarian",
        None,
        "Frenzy",
        3,
    ),
    "college-of-lore": ("College of Lore", "bard", None, "Bonus Proficiencies", 3),
    "life-domain": ("Life Domain", "cleric", None, "Disciple of Life", 3),
    "circle-of-the-land": (
        "Circle of the Land",
        "druid",
        None,
        "Circle of the Land Spells",
        3,
    ),
    "champion": ("Champion", "fighter", None, "Improved Critical", 3),
    "warrior-of-the-open-hand": (
        "Warrior of the Open Hand",
        "monk",
        None,
        "Open Hand Technique",
        3,
    ),
    "oath-of-devotion": (
        "Oath of Devotion",
        "paladin",
        None,
        "Oath of Devotion Spells",
        3,
    ),
    "hunter": ("Hunter", "ranger", None, "Hunter's Lore", 3),
    "thief": ("Thief", "rogue", None, "Fast Hands", 3),
    "draconic-sorcery": (
        "Draconic Sorcery",
        "sorcerer",
        None,
        "Draconic Resilience",
        3,
    ),
    "fiend-patron": ("Fiend Patron", "warlock", None, "Fiend Spells", 3),
    "evoker": ("Evoker", "wizard", None, "Evocation Savant", 3),
}


def _audited_catalog():
    catalog = []
    for slug, (name, parent, hit_die, feature, level) in sorted(SOURCE_KEY_BY_SLUG.items()):
        facts = []
        if hit_die is not None:
            facts.append({"kind": "hit_die", "value": hit_die, "level": None})
        facts.append({"kind": "feature", "value": feature, "level": level})
        catalog.append(
            {
                "id": slug,
                "name": name,
                "edition": "5.5e",
                "source": "System Reference Document 5.2.1",
                "publisher": "Wizards of the Coast",
                "third_party": False,
                "source_key": f"srd-2024_{slug}",
                "parent_id": parent,
                "facts": facts,
            }
        )
    return catalog


def _documents():
    return {
        "srd-2024": {
            "key": "srd-2024",
            "display_name": "5e 2024 Rules",
            "publisher": {"name": "Wizards of the Coast"},
            "licenses": [{"name": "Creative Commons Attribution 4.0"}],
            "permalink": "https://dnd.wizards.com/resources/systems-reference-document",
        }
    }


def _synthetic_records():
    records = []
    for slug, (name, parent_slug, hit_die, feature_name, level) in SOURCE_KEY_BY_SLUG.items():
        record = {
            "key": f"srd-2024_{slug}",
            "name": name,
            "document": {"key": "srd-2024"},
            "subclass_of": (
                {"key": f"srd-2024_{parent_slug}"} if parent_slug is not None else None
            ),
            "hit_dice": hit_die,
            "features": [{"name": feature_name, "gained_at": [{"level": level}]}],
            "desc": "Synthetic prose must not be copied.",
        }
        records.append(record)
    return records


def test_class_ingest_is_deterministic_allowlisted_and_fact_only(tmp_path):
    records = _synthetic_records()
    records.extend(
        [
            {
                **records[0],
                "key": "srd-2014_barbarian",
                "document": {"key": "srd-2014"},
            },
            {
                **records[0],
                "key": "third-party_barbarian",
                "document": {"key": "third-party"},
            },
        ]
    )
    snapshot = tmp_path / "snapshot"
    snapshot.mkdir()
    (snapshot / "classes.json").write_text(json.dumps(records), encoding="utf-8")
    (snapshot / "_documents.json").write_text(
        json.dumps(list(_documents().values())), encoding="utf-8"
    )
    output = tmp_path / "reference" / "classes.json"
    output.parent.mkdir()
    existing_attribution = (
        "# Attribution\n\n<!-- document: legacy -->\n## Existing source\n\n- Existing notice\n"
    )
    (output.parent / "ATTRIBUTION.md").write_text(existing_attribution, encoding="utf-8")

    assert classes.ingest_classes(snapshot, output) == 24
    first_output = output.read_text(encoding="utf-8")
    first_attribution = (output.parent / "ATTRIBUTION.md").read_text(encoding="utf-8")
    (snapshot / "classes.json").write_text(json.dumps(list(reversed(records))), encoding="utf-8")
    assert classes.ingest_classes(snapshot, output) == 24
    assert output.read_text(encoding="utf-8") == first_output
    assert (output.parent / "ATTRIBUTION.md").read_text(encoding="utf-8") == first_attribution

    catalog = json.loads(first_output)
    assert catalog == _audited_catalog()
    assert catalog[0] == {
        "id": "barbarian",
        "name": "Barbarian",
        "edition": "5.5e",
        "source": "System Reference Document 5.2.1",
        "publisher": "Wizards of the Coast",
        "third_party": False,
        "source_key": "srd-2024_barbarian",
        "parent_id": None,
        "facts": [
            {"kind": "hit_die", "value": "D12", "level": None},
            {"kind": "feature", "value": "Rage", "level": 1},
        ],
    }
    assert all("desc" not in entry for entry in catalog)
    assert all(entry["id"] != "barbarian-5e" for entry in catalog)
    assert next(entry for entry in catalog if entry["id"] == "evoker")["parent_id"] == "wizard"
    assert "## Existing source\n\n- Existing notice" in (
        output.parent / "ATTRIBUTION.md"
    ).read_text(encoding="utf-8")


def test_open5e_dispatches_class_ingest_to_class_domain(monkeypatch, tmp_path):
    calls = []

    def fake_ingest(snapshot_dir, out_path):
        calls.append((snapshot_dir, out_path))
        return 24

    monkeypatch.setattr(classes, "ingest_classes", fake_ingest)
    snapshot = tmp_path / "snapshot"
    output = tmp_path / "reference" / "classes.json"

    assert open5e._dispatch_ingest("classes", snapshot, output) == 24
    assert calls == [(snapshot, output)]


@pytest.mark.parametrize(
    ("mutate", "message"),
    [
        (lambda rows: rows.append(dict(rows[0])), "duplicate source key"),
        (
            lambda rows: rows.append({**rows[0], "key": "srd-2024_duplicate-barbarian"}),
            "duplicate id 'barbarian'",
        ),
        (
            lambda rows: rows[0]["features"][0]["gained_at"][0].update(level=0),
            "barbarian",
        ),
        (lambda rows: rows[0].update(features=[]), "barbarian"),
        (
            lambda rows: rows[-1].update(subclass_of={"key": "srd-2024_missing-parent"}),
            "evoker",
        ),
        (lambda rows: rows.pop(), "evoker"),
        (
            lambda rows: rows[0].update(document={"key": "srd-2014"}),
            "srd-2014",
        ),
    ],
)
def test_class_ingest_rejects_incomplete_or_unverified_data(mutate, message):
    records = _synthetic_records()
    mutate(records)

    with pytest.raises(ValueError, match=message):
        classes.build_class_catalog(records, _documents())


def test_class_ingest_requires_approved_rights():
    documents = _documents()
    documents["srd-2024"]["licenses"] = [{"name": "Unknown license"}]

    with pytest.raises(ValueError, match="CC BY 4.0"):
        classes.build_class_catalog(_synthetic_records(), documents)


def test_class_ingest_normalizes_audited_feature_casing_to_its_verified_name():
    records = _synthetic_records()
    paladin = next(record for record in records if record["key"] == "srd-2024_paladin")
    paladin["features"][0]["name"] = "Lay On Hands"

    catalog = classes.build_class_catalog(records, _documents())

    assert next(entry for entry in catalog if entry["id"] == "paladin")["facts"][1] == {
        "kind": "feature",
        "value": "Lay on Hands",
        "level": 1,
    }


def test_committed_classes_catalog_matches_audited_source_census_and_attribution(monkeypatch):
    read_text = Path.read_text

    def read_without_snapshot(path, *args, **kwargs):
        assert ROOT / "dnd_data" not in path.parents, f"local snapshot accessed: {path}"
        return read_text(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", read_without_snapshot)
    committed = json.loads((ROOT / "app/reference/classes.json").read_text(encoding="utf-8"))

    assert len(committed) == 24
    assert committed == _audited_catalog()
    assert all(entry["third_party"] is False for entry in committed)
    assert all(type(entry["facts"][-1]["level"]) is int for entry in committed)
    attribution = (ROOT / "app/reference/ATTRIBUTION.md").read_text(encoding="utf-8")
    assert "<!-- document: srd-2014 -->" in attribution
    assert "<!-- document: srd-2024 -->" in attribution
    assert (
        "This work includes material from the System Reference Document 5.2.1 "
        '("SRD 5.2.1") by Wizards of the Coast LLC, available at '
        "https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the "
        "Creative Commons Attribution 4.0 International License, available at "
        "https://creativecommons.org/licenses/by/4.0/legalcode."
    ) in attribution
    assert (
        "Modifications: only audited names, parent links, hit-die notation, and "
        "representative feature names and levels were projected from the source fields. "
        "The records use repo-owned slugs; no descriptive prose is copied, and "
        "non-2024 records are excluded."
    ) in attribution
