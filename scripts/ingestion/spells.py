"""Spell-specific Open5e promoted-field ownership."""

from scripts.ingestion import config, core

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "level",
    "school",
    "classes",
    "casting_time",
    "range",
    "range_text",
    "range_unit",
    "duration",
    "concentration",
    "ritual",
    "verbal",
    "somatic",
    "material",
    "material_specified",
    "saving_throw_ability",
    "attack_roll",
    "damage_roll",
    "damage_types",
    "description",
    "higher_level",
)


def _transform(raw: dict) -> dict:
    school = raw.get("school")
    if isinstance(school, dict):
        school = school.get("name")
    classes = [
        item.get("name") if isinstance(item, dict) else str(item) for item in raw.get("classes", [])
    ]
    damage_types = [
        item.get("name") if isinstance(item, dict) else str(item)
        for item in raw.get("damage_types", [])
    ]
    return {
        "level": raw["level"],
        "school": school,
        "classes": classes,
        "casting_time": raw["casting_time"],
        "range": raw.get("range"),
        "range_text": raw.get("range_text") or "",
        "range_unit": raw.get("range_unit"),
        "duration": raw["duration"],
        "concentration": bool(raw.get("concentration")),
        "ritual": bool(raw.get("ritual")),
        "verbal": bool(raw.get("verbal")),
        "somatic": bool(raw.get("somatic")),
        "material": bool(raw.get("material")),
        "material_specified": raw.get("material_specified") or "",
        "saving_throw_ability": raw.get("saving_throw_ability"),
        "attack_roll": bool(raw.get("attack_roll")),
        "damage_roll": raw.get("damage_roll") or "",
        "damage_types": damage_types,
        "description": raw["desc"],
        "higher_level": raw.get("higher_level") or "",
    }


def _flatten(raw: dict) -> dict:
    document = raw["document"]
    document_key = document["key"]
    return {
        "id": None,
        "slug": core._slug(raw["name"]),
        "name": raw["name"],
        "edition": config.EDITION_BY_DOCUMENT.get(document_key),
        "source": document["display_name"],
        "publisher": document["publisher"]["name"],
        "third_party": document_key not in config.EDITION_BY_DOCUMENT,
        "source_key": raw["key"],
        "document_key": document_key,
        **_transform(raw),
    }


def build_records(entries: list[dict], reserved: dict[str, str] | None = None) -> list[dict]:
    flat = [_flatten(entry) for entry in entries]
    core._assign_ids(flat, reserved or {}, set())
    return [{key: record[key] for key in PROJECTION} for record in flat]


def ingest(snapshot_dir, out_path, overlay_path=None) -> int:
    raise RuntimeError("use scripts.ingestion.open5e.generate_catalog")
