"""CLI and dispatch for offline Open5e reference ingestion.

Reads dnd_data/<dataset>.json written by sync_open5e.py. Keeps allowlisted documents only,
and delegates projection and generation to the owning ingestion module. Nothing under app/
imports this module, and it never touches the network.
Run from the repo root: python -m scripts.ingestion.open5e [dataset ...]
"""

import json
import sys
from pathlib import Path

from scripts.ingestion import (
    armor,
    backgrounds,
    classes,
    config,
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
    "spells": spells,
    "weapons": weapons,
}
_MEASURE_OWNERS = {
    "armor": armor,
    "backgrounds": backgrounds,
    "conditions": rules_conditions,
    "creatures": creatures,
    "feats": feats,
    "magicitems": magicitems,
    "rules": rules_conditions,
    "sections": sections,
    "spells": spells,
    "weapons": weapons,
}


def _dispatch_ingest(
    dataset: str,
    snapshot_dir: Path,
    out_path: Path,
    overlay_path: Path | None = None,
) -> int:
    if dataset not in config.CONSUMERS:
        raise ValueError(f"{dataset!r} has no consumer in CONSUMERS; not ingesting")
    owner = _INGEST_OWNERS.get(dataset)
    if owner is classes:
        return owner.ingest_classes(snapshot_dir, out_path)
    if owner is rules_conditions:
        return owner.ingest(dataset, snapshot_dir, out_path, overlay_path)
    if owner is not None:
        return owner.ingest(snapshot_dir, out_path, overlay_path)
    raise ValueError(f"{dataset!r} has no ingestion owner")


def _dispatch_measure(dataset: str) -> dict:
    entries = io.read_json(config.SNAPSHOT_DIR / f"{dataset}.json")
    documents = io._load_documents(config.SNAPSHOT_DIR)
    if documents is not None and dataset != "sections":
        from scripts.ingestion import core

        entries = core.resolve_documents(entries, documents)
    owner = _MEASURE_OWNERS.get(dataset)
    if owner is rules_conditions:
        return owner.measure_projection(dataset, entries)
    if owner is not None:
        return owner.measure_projection(entries)
    raise ValueError(f"{dataset!r} has no measurement owner")


def main() -> None:
    if sys.argv[1:2] == ["--measure"]:
        EXPECTED_CLI_ARGS = 3
        if len(sys.argv) != EXPECTED_CLI_ARGS:
            raise SystemExit("usage: python -m scripts.ingestion.open5e --measure <dataset>")
        dataset = sys.argv[2]
        print(json.dumps(_dispatch_measure(dataset), indent=2))
        return
    if not io.exists(config.SNAPSHOT_DIR / config.DOCUMENTS_FILE):
        raise SystemExit(
            f"missing dnd_data/{config.DOCUMENTS_FILE}; run python -m scripts.sync_open5e"
        )
    datasets = sys.argv[1:] or sorted(config.CONSUMERS)
    for dataset in datasets:
        count = _dispatch_ingest(
            dataset, config.SNAPSHOT_DIR, config.REFERENCE_DIR / f"{dataset}.json"
        )
        print(f"wrote {count} {dataset} entries to app/reference/{dataset}.json")


if __name__ == "__main__":
    main()
