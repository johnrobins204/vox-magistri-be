"""Magic-item-specific Open5e promoted-field ownership."""

from scripts.ingestion import config, core

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "type",
    "rarity",
    "requires_attunement",
    "attunement_detail",
    "description",
)


def _transform(raw: dict) -> dict:
    item_type = raw.get("category") or raw.get("type")
    if isinstance(item_type, dict):
        item_type = item_type.get("name")
    rarity = raw.get("rarity")
    if isinstance(rarity, dict):
        rarity = rarity.get("name")
    return {
        "type": item_type,
        "rarity": rarity,
        "requires_attunement": bool(raw.get("requires_attunement")),
        "attunement_detail": raw.get("attunement_detail"),
        "description": raw["desc"],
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
