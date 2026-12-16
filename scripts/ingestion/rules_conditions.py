"""Rules and conditions Open5e projection and ingestion."""

from pathlib import Path

from app.services.logger import get_logger
from scripts.ingestion import attribution, config, core, io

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


def resolve_documents(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    resolved: list[dict] = []
    for entry in entries:
        document = entry["document"]
        if isinstance(document, str):
            if document not in documents:
                raise ValueError(f"unknown document {document!r} for entry {entry['key']!r}")
            entry = {**entry, "document": documents[document]}
        resolved.append(entry)
    return resolved


def _expand_conditions(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    expanded: list[dict] = []
    for raw in entries:
        doc = raw.get("document")
        doc_key = doc["key"] if isinstance(doc, dict) else doc
        if doc_key != "core":
            continue
        for block in raw.get("descriptions", []):
            block_doc = block.get("document")
            target_key = block_doc["key"] if isinstance(block_doc, dict) else block_doc
            if target_key in config.DEFAULT_DOCUMENTS and target_key in documents:
                expanded.append(
                    {
                        **raw,
                        "key": f"{target_key}_{raw['key']}",
                        "document": documents[target_key],
                        "desc": block["desc"],
                    }
                )
    return expanded


def _transform(dataset: str, raw: dict) -> dict:
    desc = raw.get("desc")
    if not isinstance(desc, str) and dataset == "conditions" and isinstance(raw.get("descriptions"), list):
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


def build_records(
    dataset: str,
    entries: list[dict],
    reserved: dict[str, str] | None = None,
    overlays: list[dict] | None = None,
    allowlist: list[str] | None = None,
) -> list[dict]:
    """Project allowlisted rules or conditions and assign stable repository ids."""
    if dataset not in DATASETS:
        raise ValueError(f"unsupported dataset {dataset!r}")
    if dataset == "conditions" and any(
        (e["document"]["key"] if isinstance(e.get("document"), dict) else e.get("document"))
        == "core"
        for e in entries
    ):
        documents = io._load_documents(config.SNAPSHOT_DIR) or {}
        entries = _expand_conditions(entries, documents)

    allowed = (
        (
            config.DEFAULT_DOCUMENTS
            if dataset == "conditions"
            else config.DOCUMENT_ALLOWLIST[dataset]
        )
        if allowlist is None
        else allowlist
    )
    kept, dropped = core.filter_allowlisted(entries, allowed)
    if dropped:
        log.info("ingest.allowlist_dropped", extra={"dataset": dataset, "dropped": dropped})

    flat = [_flatten(dataset, entry) for entry in kept]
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


def measure_projection(dataset: str, entries: list[dict]) -> dict:
    """Size a rules or conditions projection for each SRD allowlist."""
    documents = io._load_documents(config.SNAPSHOT_DIR) or {}
    if dataset == "conditions":
        entries = _expand_conditions(entries, documents)
    elif documents:
        entries = resolve_documents(entries, documents)

    def measure_for(allowlist: list[str]) -> dict:
        records = build_records(dataset, entries, allowlist=allowlist)
        return {"entries": len(records), "bytes": len(core.render(records).encode("utf-8"))}

    both = measure_for(config.DEFAULT_DOCUMENTS)
    return {
        "both": both,
        config.SRD_2014: measure_for([config.SRD_2014]),
        config.SRD_2024: measure_for([config.SRD_2024]),
        "fits_both": both["bytes"] <= config.MAX_BYTES,
        "allowlist": (
            list(config.DEFAULT_DOCUMENTS)
            if both["bytes"] <= config.MAX_BYTES
            else [config.SRD_2024]
        ),
    }


def ingest(
    dataset: str,
    snapshot_dir: Path,
    out_path: Path,
    overlay_path: Path | None = None,
) -> int:
    """Generate the allowlisted rules or conditions catalog and attribution offline."""
    if dataset not in DATASETS:
        raise ValueError(f"unsupported dataset {dataset!r}")
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = io.read_json(snapshot_dir / f"{dataset}.json")
    documents = io._load_documents(snapshot_dir)
    if documents is None:
        raise ValueError(
            f"{config.DOCUMENTS_FILE} is missing in {snapshot_dir}; "
            "run python -m scripts.sync_open5e"
        )

    if dataset == "conditions":
        allowed = list(config.DEFAULT_DOCUMENTS)
        entries = _expand_conditions(entries, documents)
    else:
        allowed = config.DOCUMENT_ALLOWLIST[dataset]
        entries = resolve_documents(entries, documents)

    records = build_records(
        dataset,
        entries,
        reserved=io._load_reserved(out_path),
        overlays=io._load_overlays(dataset, overlay_path),
        allowlist=allowed,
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
