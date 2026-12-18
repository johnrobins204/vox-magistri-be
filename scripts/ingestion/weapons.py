"""Weapon-specific Open5e promoted-field ownership."""

from scripts.ingestion import config, core

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "damage_dice",
    "damage_type",
    "properties",
    "range",
    "long_range",
    "distance_unit",
    "is_simple",
    "is_improvised",
)


def _transform(raw: dict) -> dict:
    return {
        "damage_dice": raw["damage_dice"],
        "damage_type": (raw.get("damage_type") or {}).get("name"),
        "properties": [item["property"]["name"] for item in raw.get("properties") or []],
        "range": raw["range"],
        "long_range": raw["long_range"],
        "distance_unit": raw["distance_unit"],
        "is_simple": raw["is_simple"],
        "is_improvised": raw["is_improvised"],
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
