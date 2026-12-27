"""Offline generation and reconciliation for the complete Open5e catalog."""

import json
import re
import sys
import tempfile
from pathlib import Path

from scripts.ingestion import (
    armor,
    attribution,
    backgrounds,
    classes,
    config,
    core,
    creatures,
    feats,
    io,
    magicitems,
    rules_conditions,
    sections,
    spells,
    weapons,
)

_INGEST_OWNERS = {
    "armor": armor,
    "backgrounds": backgrounds,
    "classes": classes,
    "conditions": rules_conditions,
    "creatures": creatures,
    "feats": feats,
    "magicitems": magicitems,
    "rules": rules_conditions,
    "sections": sections,
    "species": core,
    "spells": spells,
    "weapons": weapons,
}
_LICENSE_SUPPORTED = re.compile(
    r"creative commons|CC(?:[-\s]|$)|open game license|OGL", re.IGNORECASE
)


def _source_key_rows(dataset: str, entries: object) -> list[tuple[str, dict]]:
    if not isinstance(entries, list):
        raise ValueError(f"{dataset} snapshot must contain a list")
    result: list[tuple[str, dict]] = []
    seen: set[str] = set()
    for index, raw in enumerate(entries):
        if not isinstance(raw, dict):
            raise ValueError(f"{dataset} record {index} is not an object")
        key = core.source_key(dataset, raw)
        if key in seen:
            raise ValueError(f"{dataset} has duplicate source key {key!r}")
        seen.add(key)
        result.append((key, raw))
    return result


def _load_sources(snapshot_dir: Path) -> tuple[dict[str, list[tuple[str, dict]]], dict[str, dict]]:
    snapshot_dir = Path(snapshot_dir)
    documents_path = snapshot_dir / config.DOCUMENTS_FILE
    if not documents_path.exists():
        raise ValueError(f"{config.DOCUMENTS_FILE} is missing in {snapshot_dir}")
    documents = io.load_documents(snapshot_dir)

    expected = {f"{dataset}.json" for dataset in config.DATASETS}
    actual = {path.name for path in snapshot_dir.glob("*.json") if not path.name.startswith("_")}
    missing = sorted(expected - actual)
    unknown = sorted(actual - expected)
    if missing:
        raise ValueError(f"missing Open5e snapshot file {missing[0]}")
    if unknown:
        raise ValueError(f"unknown Open5e dataset snapshot {unknown[0]}")

    sources: dict[str, list[tuple[str, dict]]] = {}
    for dataset in config.DATASETS:
        sources[dataset] = _source_key_rows(dataset, io.read_json(snapshot_dir / f"{dataset}.json"))

    manifest_path = snapshot_dir / config.SOURCE_MANIFEST_FILE
    if manifest_path.exists():
        manifest = io.read_json(manifest_path)
        files = manifest.get("files") if isinstance(manifest, dict) else None
        if isinstance(files, list):
            by_name = {
                item.get("file"): item
                for item in files
                if isinstance(item, dict) and isinstance(item.get("file"), str)
            }
            for dataset in config.DATASETS:
                file_name = f"{dataset}.json"
                fact = by_name.get(file_name)
                if fact is None:
                    continue
                if fact.get("count") != len(sources[dataset]):
                    raise ValueError(
                        f"{dataset} source count does not match {config.SOURCE_MANIFEST_FILE}"
                    )
                checksum = fact.get("sha256")
                if checksum and checksum != io.sha256_file(snapshot_dir / file_name):
                    raise ValueError(
                        f"{dataset} source checksum does not match {config.SOURCE_MANIFEST_FILE}"
                    )
    return sources, documents


def _resolved_document(dataset: str, raw: dict, documents: dict[str, dict]) -> tuple[str, dict]:
    key = core.document_key(dataset, raw)
    document = documents.get(key)
    if document is None:
        raise ValueError(
            f"{dataset} record {core.source_key(dataset, raw)!r} has unresolved document "
            f"{key!r}"
        )
    return key, document


def _project_owner(dataset: str, raw: dict, document: dict) -> dict:
    owner = _INGEST_OWNERS[dataset]
    resolved = dict(raw)
    if dataset == "sections":
        resolved = {
            **raw,
            "key": core.source_key(dataset, raw),
            "document": document,
            "raw_document_key": raw.get("document__slug"),
        }
    else:
        resolved["document"] = document

    flatten = getattr(owner, "_flatten", None)
    if flatten is None:
        return {}
    try:
        value = flatten(dataset, resolved) if owner is rules_conditions else flatten(resolved)
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        return {}
    projection = getattr(owner, "PROJECTION", ())
    return {key: value[key] for key in projection if key in value}


def _license_obligation(document: dict) -> tuple[list[str], str | None]:
    licenses = document.get("licenses")
    names = [
        item["name"]
        for item in licenses or []
        if isinstance(item, dict) and isinstance(item.get("name"), str) and item["name"].strip()
    ]
    if not names:
        return [], "document has no usable license metadata"
    if any(not _LICENSE_SUPPORTED.search(name) for name in names):
        return names, "document has an unsupported license obligation"
    return names, None


def _project_record(
    dataset: str,
    raw: dict,
    document_key: str,
    document: dict,
) -> dict:
    name = raw.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"{dataset} record {core.source_key(dataset, raw)!r} has no name")
    slug = core._slug(name)
    if not slug:
        raise ValueError(f"{dataset} record {core.source_key(dataset, raw)!r} has invalid name")
    publisher = document.get("publisher")
    publisher_name = publisher.get("name") if isinstance(publisher, dict) else None
    if not isinstance(publisher_name, str) or not publisher_name:
        raise ValueError(f"document {document_key!r} has no publisher")

    record = {
        "id": None,
        "slug": slug,
        "name": name,
        "edition": config.EDITION_BY_DOCUMENT.get(document_key),
        "source": document.get("display_name") or document.get("name"),
        "publisher": publisher_name,
        "third_party": document_key not in config.EDITION_BY_DOCUMENT,
        "source_key": core.source_key(dataset, raw),
        "document_key": document_key,
        "document_version": document.get("version"),
        **_project_owner(dataset, raw, document),
        "residual": core.lossless_residual(raw, dataset),
    }
    return record


def _rejection(dataset: str, key: str, document: str, category: str, reason: str) -> dict:
    return {
        "category": category,
        "reason": reason,
        "dataset": dataset,
        "source_key": key,
        "document_key": document,
    }


def _build_dataset(
    dataset: str,
    rows: list[tuple[str, dict]],
    documents: dict[str, dict],
) -> tuple[list[dict], list[dict]]:
    projected: list[dict] = []
    rejected: list[dict] = []
    for source_key, raw in rows:
        document_key, document = _resolved_document(dataset, raw, documents)
        names, license_problem = _license_obligation(document)
        if license_problem:
            rejected.append(
                _rejection(dataset, source_key, document_key, "licensing", license_problem)
            )
            continue
        if (
            any(attribution._OGL_PATTERN.search(name) for name in names)
            and not config.OGL_LICENSE_SOURCE.exists()
        ):
            raise FileNotFoundError(
                f"{document_key!r} requires OGL 1.0a but " f"{config.OGL_LICENSE_SOURCE} is missing"
            )
        try:
            projected.append(_project_record(dataset, raw, document_key, document))
        except (KeyError, TypeError, ValueError) as exc:
            rejected.append(_rejection(dataset, source_key, document_key, "technical", str(exc)))

    core._assign_ids(projected, {}, set())
    records = []
    for item in projected:
        record = dict(item)
        record.pop("slug", None)
        record.pop("id_fallbacks", None)
        records.append(record)
    records.sort(key=lambda item: item["source_key"])
    rejected.sort(key=lambda item: item["source_key"])
    return records, rejected


def _datasets_from_manifest(manifest: dict) -> list[dict]:
    datasets = manifest.get("datasets")
    if isinstance(datasets, dict):
        return [{"dataset": dataset, **facts} for dataset, facts in datasets.items()]
    if isinstance(datasets, list) and all(isinstance(item, dict) for item in datasets):
        return datasets
    raise ValueError("catalog manifest has invalid datasets")


def _source_indexes(
    sources: dict[str, list[tuple[str, dict]]],
) -> dict[str, set[str]]:
    return {dataset: {key for key, _ in rows} for dataset, rows in sources.items()}


def _build_stage(
    sources: dict[str, list[tuple[str, dict]]],
    documents: dict[str, dict],
    snapshot_dir: Path,
    output_dir: Path,
) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    dataset_facts: dict[str, dict] = {}
    all_rejections: list[dict] = []
    retained_documents: set[str] = set()
    retained_counts: dict[str, int] = {key: 0 for key in documents}

    for dataset in config.DATASETS:
        records, rejections = _build_dataset(dataset, sources[dataset], documents)
        file_name = f"{dataset}.jsonl"
        text = io.render_jsonl(records)
        path = output_dir / file_name
        path.write_bytes(text.encode("utf-8"))
        all_rejections.extend(rejections)
        retained_documents.update(record["document_key"] for record in records)
        for record in records:
            retained_counts[record["document_key"]] += 1
        dataset_facts[dataset] = {
            "file": file_name,
            "source_count": len(sources[dataset]),
            "output_count": len(records),
            "rejection_count": len(rejections),
            "line_count": len(records),
            "sha256": io.sha256_file(path),
            "source_file": f"{dataset}.json",
            "source_sha256": io.sha256_file(snapshot_dir / f"{dataset}.json"),
        }

    source_documents = {
        key: {
            "display_name": document.get("display_name"),
            "publisher": (document.get("publisher") or {}).get("name"),
            "version": document.get("version"),
            "licenses": attribution._license_names(key, documents),
            "retained_record_count": retained_counts[key],
            "status": "retained" if retained_counts[key] else "no-source-records",
        }
        for key, document in sorted(documents.items())
    }

    attribution_text = attribution.render_attribution(documents, sorted(retained_documents))
    (output_dir / config.ATTRIBUTION_FILE).write_text(attribution_text, encoding="utf-8")
    if any(attribution._uses_ogl(key, documents) for key in retained_documents):
        (output_dir / config.OGL_COPY_FILE).write_bytes(config.OGL_LICENSE_SOURCE.read_bytes())

    rejection_payload = {
        "rejections": all_rejections,
        "documents": [
            {
                "document_key": key,
                "status": facts["status"],
                "licenses": facts["licenses"],
            }
            for key, facts in source_documents.items()
            if facts["status"] != "retained"
        ],
    }
    (output_dir / config.REJECTIONS_FILE).write_text(
        io.compact_json(rejection_payload) + "\n", encoding="utf-8"
    )
    manifest = {
        "version": "1.0",
        "datasets": dataset_facts,
        "documents": source_documents,
        "totals": {
            "source_count": sum(item["source_count"] for item in dataset_facts.values()),
            "output_count": sum(item["output_count"] for item in dataset_facts.values()),
            "rejection_count": len(all_rejections),
        },
        "attribution_sha256": io.sha256_file(output_dir / config.ATTRIBUTION_FILE),
        "rejections_sha256": io.sha256_file(output_dir / config.REJECTIONS_FILE),
    }
    manifest_path = output_dir / config.CATALOG_MANIFEST_FILE
    manifest_path.write_text(io.compact_json(manifest) + "\n", encoding="utf-8")

    reconciliation = {
        "datasets": [
            {
                "dataset": dataset,
                "source_count": dataset_facts[dataset]["source_count"],
                "output_count": dataset_facts[dataset]["output_count"],
                "rejection_count": dataset_facts[dataset]["rejection_count"],
                "status": "reconciled",
            }
            for dataset in config.DATASETS
        ],
        "totals": manifest["totals"],
        "status": "reconciled",
    }
    (output_dir / config.RECONCILIATION_FILE).write_text(
        io.compact_json(reconciliation) + "\n", encoding="utf-8"
    )
    return manifest


def _index_manifest_datasets(manifest: dict) -> dict[str, dict]:
    facts_list = _datasets_from_manifest(manifest)
    seen_datasets: set[str] = set()
    facts_by_dataset: dict[str, dict] = {}
    for facts in facts_list:
        dataset = facts.get("dataset")
        if dataset in seen_datasets:
            raise ValueError(f"catalog manifest contains duplicate dataset {dataset!r}")
        if dataset not in config.DATASETS:
            raise ValueError(f"catalog manifest contains unknown dataset {dataset!r}")
        seen_datasets.add(dataset)
        facts_by_dataset[dataset] = facts
    if len(facts_list) != len(config.DATASETS):
        raise ValueError("catalog manifest dataset count mismatch")
    return facts_by_dataset


def _group_rejections_by_dataset(rejected_path: Path) -> dict[str, list[dict]]:
    rejection_payload = io.read_json(rejected_path)
    rejection_rows = (
        rejection_payload.get("rejections", [])
        if isinstance(rejection_payload, dict)
        else rejection_payload
    )
    if not isinstance(rejection_rows, list):
        raise ValueError("catalog rejection report is invalid")
    rejected_by_dataset: dict[str, list[dict]] = {dataset: [] for dataset in config.DATASETS}
    for rejection in rejection_rows:
        if not isinstance(rejection, dict) or rejection.get("dataset") not in rejected_by_dataset:
            raise ValueError("catalog rejection report contains an invalid dataset")
        rejected_by_dataset[rejection["dataset"]].append(rejection)
    return rejected_by_dataset


def _reconcile_dataset(
    dataset: str,
    facts: dict,
    output_dir: Path,
    source_keys: set[str],
    rejections: list[dict],
) -> set[str]:
    path = output_dir / facts["file"]
    if facts.get("source_count") != len(source_keys):
        raise ValueError(f"{dataset} source count mismatch")
    if not path.exists():
        raise ValueError(f"{dataset} catalog file is missing: {path.name}")
    lines = path.read_text(encoding="utf-8").splitlines()
    records = [json.loads(line) for line in lines]
    output_keys = [record.get("source_key") for record in records]
    if len(output_keys) != len(set(output_keys)):
        raise ValueError(f"{dataset} output contains duplicate source key")
    if facts.get("output_count") != len(records) or facts.get("line_count") != len(lines):
        raise ValueError(f"{dataset} output count mismatch")
    if facts.get("rejection_count") != len(rejections):
        raise ValueError(f"{dataset} rejection count mismatch")
    if facts.get("sha256") != io.sha256_file(path):
        raise ValueError(f"{dataset} catalog checksum mismatch")
    rejected_keys = [item.get("source_key") for item in rejections]
    if set(output_keys) & set(rejected_keys):
        raise ValueError(f"{dataset} key appears in output and rejection evidence")
    if set(output_keys) | set(rejected_keys) != source_keys:
        missing = sorted(source_keys - set(output_keys) - set(rejected_keys))
        extra = sorted((set(output_keys) | set(rejected_keys)) - source_keys)
        detail = missing[0] if missing else extra[0]
        raise ValueError(f"{dataset} source key partition mismatch for {detail!r}")
    retained: set[str] = set()
    for record in records:
        if "residual" not in record or "document_version" not in record:
            raise ValueError(
                f"{dataset} source key {record.get('source_key')!r} lacks provenance"
            )
        retained.add(record["document_key"])
    return retained


def _verify_catalog_evidence(
    output_dir: Path,
    manifest: dict,
    documents: dict,
    retained_documents: list[str],
    rejected_path: Path,
) -> None:
    expected_attribution = attribution.render_attribution(documents, retained_documents)
    actual_attribution = (output_dir / config.ATTRIBUTION_FILE).read_text(encoding="utf-8")
    if actual_attribution != expected_attribution:
        raise ValueError("catalog attribution mismatch")
    if manifest.get("attribution_sha256") != io.sha256_file(output_dir / config.ATTRIBUTION_FILE):
        raise ValueError("catalog attribution checksum mismatch")
    if manifest.get("rejections_sha256") != io.sha256_file(rejected_path):
        raise ValueError("catalog rejection checksum mismatch")
    reconciliation = io.read_json(output_dir / config.RECONCILIATION_FILE)
    if reconciliation.get("status") != "reconciled":
        raise ValueError("catalog reconciliation evidence is incomplete")


def reconcile_catalog(snapshot_dir: Path, output_dir: Path) -> dict:
    """Fail loudly on any source-to-output, manifest, or attribution mismatch."""
    sources, documents = _load_sources(Path(snapshot_dir))
    output_dir = Path(output_dir)
    manifest_path = output_dir / config.CATALOG_MANIFEST_FILE
    if not manifest_path.exists():
        raise ValueError(f"missing catalog manifest {config.CATALOG_MANIFEST_FILE}")
    manifest = io.read_json(manifest_path)
    facts_by_dataset = _index_manifest_datasets(manifest)
    rejected_path = output_dir / config.REJECTIONS_FILE
    rejected_by_dataset = _group_rejections_by_dataset(rejected_path)
    source_indexes = _source_indexes(sources)

    retained_documents: set[str] = set()
    for dataset in config.DATASETS:
        retained_documents.update(
            _reconcile_dataset(
                dataset,
                facts_by_dataset[dataset],
                output_dir,
                source_indexes[dataset],
                rejected_by_dataset[dataset],
            )
        )
    _verify_catalog_evidence(
        output_dir, manifest, documents, sorted(retained_documents), rejected_path
    )
    return manifest



def _commit_stage(stage: Path, output_dir: Path) -> None:
    names = [
        *(f"{dataset}.jsonl" for dataset in config.DATASETS),
        config.CATALOG_MANIFEST_FILE,
        config.REJECTIONS_FILE,
        config.RECONCILIATION_FILE,
        config.ATTRIBUTION_FILE,
        config.OGL_COPY_FILE,
    ]
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        source = stage / name
        if source.exists():
            io.replace_file(output_dir / name, source.read_bytes())
        elif name == config.OGL_COPY_FILE:
            (output_dir / name).unlink(missing_ok=True)
    for dataset in config.DATASETS:
        (output_dir / f"{dataset}.json").unlink(missing_ok=True)


def generate_catalog(snapshot_dir: Path, output_dir: Path) -> dict:
    """Build and validate every output in staging, then replace committed files."""
    sources, documents = _load_sources(Path(snapshot_dir))
    output_dir = Path(output_dir)
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output_dir.parent, prefix=".open5e-catalog-") as temporary:
        stage = Path(temporary)
        manifest = _build_stage(sources, documents, Path(snapshot_dir), stage)
        reconcile_catalog(snapshot_dir, stage)
        _commit_stage(stage, output_dir)
    return manifest


def main() -> None:
    if sys.argv[1:]:
        raise SystemExit("usage: python -m scripts.ingestion.open5e")
    manifest = generate_catalog(config.SNAPSHOT_DIR, config.REFERENCE_DIR)
    totals = manifest["totals"]
    print(
        f"generated {totals['output_count']} records across {len(config.DATASETS)} "
        f"datasets ({totals['rejection_count']} rejected)"
    )


if __name__ == "__main__":
    main()
