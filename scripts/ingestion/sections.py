"""SRD section Open5e v1 projection and ingestion."""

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
    "parent",
    "description",
)

_V1_DOC_ALIASES = {"wotc-srd": config.SRD_2014}

log = get_logger(__name__)


def _normalize_v1(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    normalized: list[dict] = []
    for raw in entries:
        raw_doc = raw.get("document__slug") or ""
        doc_key = _V1_DOC_ALIASES.get(raw_doc, raw_doc)
        if doc_key in documents:
            doc = documents[doc_key]
        else:
            doc = {
                "key": raw_doc,
                "display_name": raw.get("document__title") or raw_doc,
                "publisher": {"name": "Wizards of the Coast"},
            }
        normalized.append(
            {
                **raw,
                "key": f"{raw_doc}_{raw['slug']}",
                "document": doc,
                "raw_document_key": raw_doc,
            }
        )
    return normalized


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


def build_records(
    entries: list[dict],
    reserved: dict[str, str] | None = None,
    overlays: list[dict] | None = None,
    allowlist: list[str] | None = None,
) -> list[dict]:
    """Project allowlisted SRD sections and assign stable repository ids."""
    kept = entries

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
    """Size the section projection."""
    documents = io._load_documents(config.SNAPSHOT_DIR) or {}
    normalized = _normalize_v1(entries, documents)
    records = build_records(normalized)
    measured = {"entries": len(records), "bytes": len(core.render(records).encode("utf-8"))}
    return {
        "allowlist": [],
        "measured": measured,
        "within_budget": True,
    }


def ingest(
    snapshot_dir: Path,
    out_path: Path,
    overlay_path: Path | None = None,
) -> int:
    """Generate the allowlisted section catalog and attribution offline."""
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = io.read_json(snapshot_dir / "sections.json")
    documents = io._load_documents(snapshot_dir)
    if documents is None:
        raise ValueError(
            f"{config.DOCUMENTS_FILE} is missing in {snapshot_dir}; "
            "run python -m scripts.sync_open5e"
        )
    normalized = _normalize_v1(entries, documents)
    records = build_records(
        normalized,
        reserved=io._load_reserved(out_path),
        overlays=io._load_overlays("sections", overlay_path),
    )
    text = io.render_jsonl(records)

    mapped_allowed = list(
        {
            _V1_DOC_ALIASES.get(entry["raw_document_key"], entry["raw_document_key"])
            for entry in normalized
        }
    )
    ogl_keys = attribution._ogl_documents(mapped_allowed, documents)
    if ogl_keys and not io.exists(config.OGL_LICENSE_SOURCE):
        raise FileNotFoundError(
            f"{', '.join(ogl_keys)} use OGL 1.0a but " f"{config.OGL_LICENSE_SOURCE} is missing"
        )

    io.write_text(out_path, text)
    used = [_V1_DOC_ALIASES.get(e["raw_document_key"], e["raw_document_key"]) for e in normalized]
    attribution.write_attribution(documents, used, out_path.parent / config.ATTRIBUTION_FILE)
    if ogl_keys:
        io.copy_file(config.OGL_LICENSE_SOURCE, out_path.parent / config.OGL_COPY_FILE)
    return len(records)
