"""SRD section Open5e v1 projection and ingestion."""


from app.services.logger import get_logger
from scripts.ingestion import config, core

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "parent",
    "description",
)

_V1_DOC_ALIASES = {"wotc-srd": config.SRD_2014}

log = get_logger(__name__)

def _flatten(raw: dict) -> dict:
    document = raw["document"]
    document_key = document["key"]
    slug = core._slug(raw["name"])
    if not slug:
        raise ValueError(f"name {raw['name']!r} yields an empty id")
    description = raw.get("desc")
    if not isinstance(description, str):
        raise ValueError(f"description of {raw.get('key')!r} is not a string")
    return {
        "id": None,
        "slug": slug,
        "name": raw["name"],
        "edition": config.EDITION_BY_DOCUMENT.get(document_key),
        "source": document["display_name"],
        "publisher": document["publisher"]["name"],
        "third_party": document_key not in config.EDITION_BY_DOCUMENT,
        "source_key": raw["key"],
        "document_key": document_key,
        "id_fallbacks": [core._slug(raw["slug"])],
        "parent": raw.get("parent"),
        "description": description,
    }

