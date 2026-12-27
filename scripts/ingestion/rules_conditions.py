"""Rules and conditions Open5e projection and ingestion."""


from app.services.logger import get_logger
from scripts.ingestion import config, core

DATASETS = ("conditions", "rules")

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "description",
)

log = get_logger(__name__)

def _transform(dataset: str, raw: dict) -> dict:
    desc = raw.get("desc")
    if (
        not isinstance(desc, str)
        and dataset == "conditions"
        and isinstance(raw.get("descriptions"), list)
    ):
        doc = raw.get("document")
        doc_key = doc["key"] if isinstance(doc, dict) else doc
        for block in raw["descriptions"]:
            block_doc = block.get("document")
            target_key = block_doc["key"] if isinstance(block_doc, dict) else block_doc
            if target_key == doc_key and isinstance(block.get("desc"), str):
                desc = block["desc"]
                break
    if not isinstance(desc, str):
        raise ValueError(f"desc of {raw['key']!r} is not a string")
    result: dict = {"description": desc}
    if dataset == "rules":
        result["id_fallbacks"] = [core._slug(raw["key"])]
    return result

def _flatten(dataset: str, raw: dict) -> dict:
    document = raw["document"]
    document_key = document["key"]
    slug = core._slug(raw["name"])
    if not slug:
        raise ValueError(f"name {raw['name']!r} yields an empty id")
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
        **_transform(dataset, raw),
    }

