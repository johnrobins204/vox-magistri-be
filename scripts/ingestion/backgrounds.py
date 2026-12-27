"""Background-specific Open5e promoted-field ownership."""

from scripts.ingestion import config, core

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "description",
    "benefits",
)

def _benefits(raw: dict) -> list[dict]:
    return [
        {"name": item.get("name"), "description": item.get("desc"), "type": item.get("type")}
        for item in raw["benefits"]
    ]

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
        "description": raw["desc"],
        "benefits": _benefits(raw),
    }

