"""Armor-specific Open5e promoted-field ownership."""

from scripts.ingestion import config, core

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "category",
    "ac_base",
    "ac_add_dexmod",
    "ac_cap_dexmod",
    "grants_stealth_disadvantage",
    "strength_score_required",
)


def _transform(raw: dict) -> dict:
    return {
        "category": raw["category"],
        "ac_base": raw["ac_base"],
        "ac_add_dexmod": raw["ac_add_dexmod"],
        "ac_cap_dexmod": raw["ac_cap_dexmod"],
        "grants_stealth_disadvantage": raw["grants_stealth_disadvantage"],
        "strength_score_required": raw["strength_score_required"],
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
    """Compatibility wrapper removed from the complete catalog generator."""
    raise RuntimeError("use scripts.ingestion.open5e.generate_catalog")
