"""SPEC-0088 WP-3: lazy manifest-backed catalog runtime."""

import hashlib
import json
from pathlib import Path

import pytest

from app.reference.catalogs import (
    CATALOG_DATASETS,
    CatalogRuntime,
    CatalogRuntimeError,
)


def _condition(index: int, *, source_key: str | None = None) -> dict:
    return {
        "id": f"condition-{index}",
        "name": f"Condition {index}",
        "edition": "5e",
        "source": "5e 2014 Rules",
        "publisher": "Wizards of the Coast",
        "third_party": False,
        "source_key": source_key or f"srd_condition-{index}",
        "document_key": "srd-2014",
        "document_version": None,
        "description": f"Description {index}",
        "residual": {},
    }


def _write_runtime(
    root: Path,
    records: dict[str, list[object] | list[str]] | None = None,
) -> Path:
    records = records or {"conditions": [_condition(1)]}
    manifest_datasets: dict[str, dict] = {}
    reconciliation_datasets: list[dict] = []
    for dataset in CATALOG_DATASETS:
        lines = records.get(dataset, [])
        text = "\n".join(
            line if isinstance(line, str) else json.dumps(line, separators=(",", ":"))
            for line in lines
        )
        if lines:
            text += "\n"
        path = root / f"{dataset}.jsonl"
        path.write_text(text, encoding="utf-8")
        count = len(lines)
        manifest_datasets[dataset] = {
            "file": path.name,
            "line_count": count,
            "output_count": count,
            "rejection_count": 0,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "source_count": count,
            "source_file": f"{dataset}.json",
            "source_sha256": "0" * 64,
        }
        reconciliation_datasets.append(
            {
                "dataset": dataset,
                "output_count": count,
                "rejection_count": 0,
                "source_count": count,
                "status": "reconciled",
            }
        )
    manifest = {
        "version": "1.0",
        "datasets": manifest_datasets,
        "documents": {},
        "attribution_sha256": "0" * 64,
        "rejections_sha256": "0" * 64,
        "totals": {
            "source_count": len(records.get("conditions", [])),
            "output_count": len(records.get("conditions", [])),
            "rejection_count": 0,
        },
    }
    (root / "_catalog-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (root / "_reconciliation.json").write_text(
        json.dumps(
            {
                "datasets": reconciliation_datasets,
                "status": "reconciled",
                "totals": manifest["totals"],
            }
        ),
        encoding="utf-8",
    )
    return root


def test_run_01_build_validates_inventory_without_parsing_records(tmp_path):
    _write_runtime(tmp_path, {"conditions": ["not valid json"]})

    runtime = CatalogRuntime.from_directory(tmp_path)

    assert set(runtime) == CATALOG_DATASETS
    assert runtime.inventory.total_output_count == 1
    with pytest.raises(CatalogRuntimeError, match="malformed_json"):
        runtime.page("conditions", 1, 10)


def test_run_02_pages_exact_range_and_preserves_stable_order(tmp_path):
    _write_runtime(tmp_path, {"conditions": [_condition(i) for i in range(5)]})
    runtime = CatalogRuntime.from_directory(tmp_path)

    page = runtime.page("conditions", 2, 2)

    assert [item.id for item in page.entries] == ["condition-2", "condition-3"]
    assert page.model_dump(include={"dataset", "page", "page_size", "total", "next_page"}) == {
        "dataset": "conditions",
        "page": 2,
        "page_size": 2,
        "total": 5,
        "next_page": 3,
    }


@pytest.mark.parametrize(
    ("line", "reason"),
    [
        ("{broken", "malformed_json"),
        (json.dumps(_condition(1) | {"edition": "six"}), "invalid_record"),
    ],
)
def test_run_02_rejects_bad_jsonl_records_lazily(tmp_path, line, reason):
    _write_runtime(tmp_path, {"conditions": [line]})
    runtime = CatalogRuntime.from_directory(tmp_path)

    with pytest.raises(CatalogRuntimeError, match=reason):
        runtime.page("conditions", 1, 10)


def test_run_02_rejects_duplicate_ids_and_source_keys_in_exact_page(tmp_path):
    duplicate_id = _condition(3) | {"id": "condition-2"}
    duplicate_key = _condition(5) | {"source_key": "srd_condition-4"}
    records = [
        _condition(0),
        _condition(1),
        _condition(2),
        duplicate_id,
        _condition(4),
        duplicate_key,
    ]
    _write_runtime(tmp_path, {"conditions": records})
    runtime = CatalogRuntime.from_directory(tmp_path)

    with pytest.raises(CatalogRuntimeError, match="duplicate_id"):
        runtime.page("conditions", 2, 2)
    with pytest.raises(CatalogRuntimeError, match="duplicate_source_key"):
        runtime.page("conditions", 3, 2)


@pytest.mark.parametrize(("page", "page_size"), [(0, 10), (1, 0), (1, 201), (3, 2)])
def test_run_02_rejects_invalid_pagination(tmp_path, page, page_size):
    _write_runtime(tmp_path, {"conditions": [_condition(1), _condition(2)]})
    runtime = CatalogRuntime.from_directory(tmp_path)

    with pytest.raises(ValueError, match="pagination"):
        runtime.page("conditions", page, page_size)


def test_run_01_reconciliation_and_inventory_are_typed_public_metadata(tmp_path):
    root = _write_runtime(tmp_path, {"conditions": [_condition(1), _condition(2)]})
    runtime = CatalogRuntime.from_directory(root)

    assert len(runtime.inventory.datasets) == 12
    assert runtime.inventory.datasets[0].file.endswith(".jsonl")
    assert runtime.reconciliation.status == "reconciled"
    assert runtime.reconciliation.total_output_count == 2
