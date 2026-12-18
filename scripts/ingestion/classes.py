"""Audited class and subclass Open5e projection and ingestion."""

from pathlib import Path

from app.constants import RULES
from scripts.ingestion import attribution, config, core, io

PROJECTION = (
    "description",
    "hit_dice",
    "subclass_of",
    "features",
    "saving_throws",
    "caster_type",
    "primary_abilities",
)

# Audited source key -> (verified name, parent source key, hit die, feature name, level).
# Subclass hit dice in the upstream snapshot are not projected.
AUDITED_CLASS_FACTS: dict[str, tuple[str, str | None, str | None, str, int]] = {
    "srd-2024_barbarian": ("Barbarian", None, "D12", "Rage", 1),
    "srd-2024_bard": ("Bard", None, "D8", "Bardic Inspiration", 1),
    "srd-2024_cleric": ("Cleric", None, "D8", "Divine Order", 1),
    "srd-2024_druid": ("Druid", None, "D8", "Druidic", 1),
    "srd-2024_fighter": ("Fighter", None, "D10", "Fighting Style", 1),
    "srd-2024_monk": ("Monk", None, "D8", "Martial Arts", 1),
    "srd-2024_paladin": ("Paladin", None, "D10", "Lay on Hands", 1),
    "srd-2024_ranger": ("Ranger", None, "D10", "Favored Enemy", 1),
    "srd-2024_rogue": ("Rogue", None, "D8", "Sneak Attack", 1),
    "srd-2024_sorcerer": ("Sorcerer", None, "D6", "Innate Sorcery", 1),
    "srd-2024_warlock": ("Warlock", None, "D8", "Pact Magic", 1),
    "srd-2024_wizard": ("Wizard", None, "D6", "Arcane Recovery", 1),
    "srd-2024_path-of-the-berserker": (
        "Path of the Berserker",
        "srd-2024_barbarian",
        None,
        "Frenzy",
        3,
    ),
    "srd-2024_college-of-lore": (
        "College of Lore",
        "srd-2024_bard",
        None,
        "Bonus Proficiencies",
        3,
    ),
    "srd-2024_life-domain": (
        "Life Domain",
        "srd-2024_cleric",
        None,
        "Disciple of Life",
        3,
    ),
    "srd-2024_circle-of-the-land": (
        "Circle of the Land",
        "srd-2024_druid",
        None,
        "Circle of the Land Spells",
        3,
    ),
    "srd-2024_champion": (
        "Champion",
        "srd-2024_fighter",
        None,
        "Improved Critical",
        3,
    ),
    "srd-2024_warrior-of-the-open-hand": (
        "Warrior of the Open Hand",
        "srd-2024_monk",
        None,
        "Open Hand Technique",
        3,
    ),
    "srd-2024_oath-of-devotion": (
        "Oath of Devotion",
        "srd-2024_paladin",
        None,
        "Oath of Devotion Spells",
        3,
    ),
    "srd-2024_hunter": (
        "Hunter",
        "srd-2024_ranger",
        None,
        "Hunter's Lore",
        3,
    ),
    "srd-2024_thief": (
        "Thief",
        "srd-2024_rogue",
        None,
        "Fast Hands",
        3,
    ),
    "srd-2024_draconic-sorcery": (
        "Draconic Sorcery",
        "srd-2024_sorcerer",
        None,
        "Draconic Resilience",
        3,
    ),
    "srd-2024_fiend-patron": (
        "Fiend Patron",
        "srd-2024_warlock",
        None,
        "Fiend Spells",
        3,
    ),
    "srd-2024_evoker": (
        "Evoker",
        "srd-2024_wizard",
        None,
        "Evocation Savant",
        3,
    ),
}


def _class_document_key(record: dict) -> str | None:
    document = record.get("document")
    if isinstance(document, str):
        return document
    if isinstance(document, dict):
        key = document.get("key")
        return key if isinstance(key, str) else None
    return None


def _validate_class_document(documents: dict[str, dict]) -> dict:
    document = documents.get(config.SRD_2024)
    if document is None:
        raise ValueError(f"{config.DOCUMENTS_FILE} has no {config.SRD_2024!r} document")
    publisher = document.get("publisher")
    if not isinstance(publisher, dict) or publisher.get("name") != "Wizards of the Coast":
        raise ValueError(f"{config.SRD_2024!r} publisher is not the audited publisher")
    document_licenses = document.get("licenses")
    if not isinstance(document_licenses, list):
        raise ValueError(f"{config.SRD_2024!r} has no valid license metadata")
    licenses = [
        item["name"].casefold()
        for item in document_licenses
        if isinstance(item, dict) and isinstance(item.get("name"), str)
    ]
    if not any(
        "creative commons attribution 4.0" in name or "cc by 4.0" in name for name in licenses
    ):
        raise ValueError(f"{config.SRD_2024!r} is missing the audited CC BY 4.0 license")
    return document


def build_class_catalog(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    """Validate the audited 2024 class census and project its approved fact subset."""
    document = _validate_class_document(documents)
    by_key: dict[str, dict] = {}
    seen_slugs: dict[str, str] = {}

    for record in entries:
        if not isinstance(record, dict):
            raise ValueError(f"invalid class record {record!r}: expected an object")
        source_key = record.get("key")
        if not isinstance(source_key, str) or not source_key:
            raise ValueError("class record has a missing or invalid source key")
        document_key = _class_document_key(record)
        if source_key in AUDITED_CLASS_FACTS and document_key != config.SRD_2024:
            raise ValueError(
                f"{source_key!r} has document {document_key!r}; " f"expected {config.SRD_2024!r}"
            )
        if document_key != config.SRD_2024:
            continue
        if source_key in by_key:
            raise ValueError(f"duplicate source key {source_key!r}")
        by_key[source_key] = record

        name = record.get("name")
        if isinstance(name, str):
            slug = core._slug(name)
            if slug in seen_slugs:
                raise ValueError(
                    f"duplicate id {slug!r} from {seen_slugs[slug]!r} and {source_key!r}"
                )
            seen_slugs[slug] = source_key

    unexpected = sorted(set(by_key) - set(AUDITED_CLASS_FACTS))
    missing = sorted(set(AUDITED_CLASS_FACTS) - set(by_key))
    if unexpected or missing:
        details = []
        if unexpected:
            details.append(f"unexpected srd-2024 source keys: {', '.join(unexpected)}")
        if missing:
            details.append(f"missing audited source keys: {', '.join(missing)}")
        raise ValueError("; ".join(details))

    id_by_source_key = {
        source_key: core._slug(name)
        for source_key, (name, _, _, _, _) in AUDITED_CLASS_FACTS.items()
    }
    catalog: list[dict] = []
    for source_key, (
        expected_name,
        parent_key,
        hit_die,
        feature_name,
        level,
    ) in AUDITED_CLASS_FACTS.items():
        record = by_key[source_key]
        if record.get("name") != expected_name:
            raise ValueError(
                f"{source_key!r} name {record.get('name')!r} does not match audited "
                f"name {expected_name!r}"
            )
        class_id = core._slug(expected_name)
        if not core._ID_PATTERN.fullmatch(class_id):
            raise ValueError(f"{source_key!r} yields invalid repo id {class_id!r}")

        subclass = record.get("subclass_of")
        actual_parent_key = subclass.get("key") if isinstance(subclass, dict) else None
        if actual_parent_key != parent_key:
            raise ValueError(
                f"{source_key!r} parent {actual_parent_key!r} does not match audited "
                f"parent {parent_key!r}"
            )
        if parent_key is not None and parent_key not in id_by_source_key:
            raise ValueError(f"{source_key!r} references missing parent {parent_key!r}")

        facts: list[dict] = []
        if hit_die is not None:
            actual_die = record.get("hit_dice")
            if actual_die != hit_die:
                raise ValueError(
                    f"{source_key!r} hit_dice {actual_die!r} does not match audited "
                    f"hit die {hit_die!r}"
                )
            facts.append({"kind": "hit_die", "value": hit_die, "level": None})

        features = record.get("features")
        if not isinstance(features, list):
            raise ValueError(f"{source_key!r} has no valid features array")
        named_features = [
            feature
            for feature in features
            if isinstance(feature, dict)
            and isinstance(feature.get("name"), str)
            and feature["name"].casefold() == feature_name.casefold()
        ]
        if any(not isinstance(feature.get("gained_at"), list) for feature in named_features):
            raise ValueError(
                f"{source_key!r} feature {feature_name!r} has invalid gained_at levels"
            )
        found_level = any(
            isinstance(gained, dict)
            and type(gained.get("level")) is int
            and 1 <= gained["level"] <= RULES.max_character_level
            and gained["level"] == level
            for feature in named_features
            for gained in feature.get("gained_at", [])
        )
        if not found_level:
            raise ValueError(
                f"{source_key!r} is missing audited feature {feature_name!r} at level "
                f"{level} (1-20)"
            )
        facts.append({"kind": "feature", "value": feature_name, "level": level})
        if not facts:
            raise ValueError(f"{source_key!r} has no audited facts")

        catalog.append(
            {
                "id": class_id,
                "name": expected_name,
                "edition": "5.5e",
                "source": "System Reference Document 5.2.1",
                "publisher": document["publisher"]["name"],
                "third_party": False,
                "source_key": source_key,
                "parent_id": id_by_source_key[parent_key] if parent_key else None,
                "facts": facts,
            }
        )

    ids = [record["id"] for record in catalog]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate repo-owned class ids in audited census")
    return sorted(catalog, key=lambda record: record["id"])


def _flatten(raw: dict) -> dict:
    document = raw["document"]
    document_key = document["key"]
    return {
        "description": raw.get("desc"),
        "hit_dice": raw.get("hit_dice"),
        "subclass_of": raw.get("subclass_of"),
        "features": raw.get("features"),
        "saving_throws": raw.get("saving_throws"),
        "caster_type": raw.get("caster_type"),
        "primary_abilities": raw.get("primary_abilities"),
        "document_key": document_key,
    }


def ingest_classes(snapshot_dir: Path, out_path: Path) -> int:
    """Generate the audited 2024-only class catalog and its attribution offline."""
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = io.read_json(snapshot_dir / "classes.json")
    documents = io._load_documents(snapshot_dir)
    if documents is None:
        raise ValueError(f"{config.DOCUMENTS_FILE} is missing in {snapshot_dir}")
    records = build_class_catalog(entries, documents)
    text = io.render_jsonl(records)

    io.make_parent(out_path)
    io.write_text(out_path, text)
    attribution.write_attribution(
        documents, [config.SRD_2024], out_path.parent / config.ATTRIBUTION_FILE
    )
    return len(records)
