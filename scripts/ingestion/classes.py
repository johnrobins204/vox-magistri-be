"""Class and subclass Open5e projection."""

PROJECTION = (
    "description",
    "hit_dice",
    "subclass_of",
    "features",
    "saving_throws",
    "caster_type",
    "primary_abilities",
)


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
