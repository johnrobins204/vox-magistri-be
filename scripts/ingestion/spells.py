"""Spell-specific Open5e projection and ingestion."""

from pathlib import Path

from app.services.logger import get_logger
from scripts.ingestion import attribution, config, core, io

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

log = get_logger(__name__)


def _transform(raw: dict) -> dict:
    school = raw.get("school")
    if isinstance(school, dict):
        school = school.get("name")
    classes = [c["name"] if isinstance(c, dict) else str(c) for c in raw.get("classes") or []]
    damage_types = [
        d["name"] if isinstance(d, dict) else str(d) for d in raw.get("damage_types") or []
    ]
    description = raw.get("desc")
    if not isinstance(description, str):
        raise ValueError(f"description of {raw.get('key')!r} is not a string")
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
        "description": description,
        "higher_level": raw.get("higher_level") or "",
    }


def _flatten(raw: dict) -> dict:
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
        **_transform(raw),
    }


def build_records(
    entries: list[dict],
    reserved: dict[str, str] | None = None,
    overlays: list[dict] | None = None,
    allowlist: list[str] | None = None,
) -> list[dict]:
    """Project allowlisted spells and assign stable repository ids."""
    allowed = config.DOCUMENT_ALLOWLIST["spells"] if allowlist is None else allowlist
    kept, dropped = core.filter_allowlisted(entries, allowed)
    if dropped:
        log.info("ingest.allowlist_dropped", extra={"dataset": "spells", "dropped": dropped})

    flat = [_flatten(entry) for entry in kept]
    overlay_by_id: dict[str, dict] = {}
    for overlay in overlays or []:
        if overlay["id"] in overlay_by_id:
            raise ValueError(f"duplicate overlay id {overlay['id']!r}")
        overlay_by_id[overlay["id"]] = overlay

    core._assign_ids(flat, reserved or {}, set(overlay_by_id))
    records: list[dict] = []
    matched: set[str] = set()
    for record in flat:
        projected = {key: record[key] for key in PROJECTION}
        if record["id"] in overlay_by_id:
            projected.update(overlay_by_id[record["id"]])
            matched.add(record["id"])
        records.append(projected)
    records.extend(overlay for oid, overlay in overlay_by_id.items() if oid not in matched)

    seen: set[str] = set()
    for record in records:
        if not core._ID_PATTERN.fullmatch(record["id"]):
            raise ValueError(f"invalid id {record['id']!r}")
        if record["id"] in seen:
            raise ValueError(f"duplicate id {record['id']!r}")
        seen.add(record["id"])
    return records


def measure_projection(entries: list[dict]) -> dict:
    """Size the spell projection for each SRD allowlist."""

    def measure_for(allowlist: list[str]) -> dict:
        records = build_records(entries, allowlist=allowlist)
        return {"entries": len(records), "bytes": len(core.render(records).encode("utf-8"))}

    both = measure_for(config.DEFAULT_DOCUMENTS)
    return {
        "both": both,
        config.SRD_2014: measure_for([config.SRD_2014]),
        config.SRD_2024: measure_for([config.SRD_2024]),
        "fits_both": both["bytes"] <= config.MAX_BYTES and both["entries"] <= config.MAX_ENTRIES,
        "allowlist": (
            list(config.DEFAULT_DOCUMENTS)
            if both["bytes"] <= config.MAX_BYTES and both["entries"] <= config.MAX_ENTRIES
            else [config.SRD_2024]
        ),
    }


def ingest(
    snapshot_dir: Path,
    out_path: Path,
    overlay_path: Path | None = None,
) -> int:
    """Generate the allowlisted spell catalog and attribution offline."""
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = io.read_json(snapshot_dir / "spells.json")
    allowed = config.DOCUMENT_ALLOWLIST["spells"]
    documents = io._load_documents(snapshot_dir)
    if documents is None:
        raise ValueError(
            f"{config.DOCUMENTS_FILE} is missing in {snapshot_dir}; "
            "run python -m scripts.sync_open5e"
        )
    entries = core.resolve_documents(entries, documents)
    records = build_records(
        entries,
        reserved=io._load_reserved(out_path),
        overlays=io._load_overlays("spells", overlay_path),
    )
    text = core.check_budget(records)

    ogl_keys = attribution._ogl_documents(allowed, documents)
    if ogl_keys and not io.exists(config.OGL_LICENSE_SOURCE):
        raise FileNotFoundError(
            f"{', '.join(ogl_keys)} allowlisted under OGL 1.0a but "
            f"{config.OGL_LICENSE_SOURCE} is missing"
        )

    io.write_text(out_path, text)
    kept, _ = core.filter_allowlisted(entries, allowed)
    used = [entry["document"]["key"] for entry in kept]
    attribution.write_attribution(documents, used, out_path.parent / config.ATTRIBUTION_FILE)
    if ogl_keys:
        io.copy_file(config.OGL_LICENSE_SOURCE, out_path.parent / config.OGL_COPY_FILE)
    return len(records)
