"""SPEC-0088 WP-1: complete, lossless Open5e catalog contract."""

import hashlib
import json
from pathlib import Path

import pytest

from scripts import sync_open5e
from scripts.ingestion import config
from scripts.ingestion import open5e as ingest_open5e

ROOT = Path(__file__).resolve().parents[2]
DATASETS = frozenset(
    {
        "armor",
        "backgrounds",
        "classes",
        "conditions",
        "creatures",
        "feats",
        "magicitems",
        "rules",
        "sections",
        "species",
        "spells",
        "weapons",
    }
)


def _document(key: str, *, licensed: bool = True) -> dict:
    return {
        "key": key,
        "name": key,
        "display_name": key.title(),
        "publisher": {"name": "Fixture Publisher", "key": "fixture"},
        "gamesystem": {"name": "5e", "key": "5e"},
        "permalink": f"https://example.invalid/{key}",
        "version": "1.0",
        "licenses": (
            [{"name": "Creative Commons Attribution 4.0", "key": "cc-by-40"}] if licensed else []
        ),
    }


def _record(dataset: str, key: str, document: str, **extra: object) -> dict:
    return {
        "key": key,
        "name": f"{dataset} {key}",
        "document": document,
        **extra,
    }


def _write_snapshot(path: Path, records: dict[str, list[dict]], documents: list[dict]) -> Path:
    path.mkdir()
    (path / "_documents.json").write_text(json.dumps(documents), encoding="utf-8")
    for dataset in DATASETS:
        (path / f"{dataset}.json").write_text(
            json.dumps(records.get(dataset, [])), encoding="utf-8"
        )
    return path


def _dataset_facts(manifest: dict, dataset: str) -> dict:
    datasets = manifest["datasets"]
    if isinstance(datasets, dict):
        return datasets[dataset]
    return next(item for item in datasets if item["dataset"] == dataset)


def _read_rejections(path: Path) -> list[dict]:
    value = json.loads(path.read_text(encoding="utf-8"))
    return value.get("rejections", []) if isinstance(value, dict) else value


def _generate(snapshot: Path, output: Path) -> dict:
    generator = getattr(ingest_open5e, "generate_catalog", None)
    assert callable(generator), "Open5e generation lacks a complete-catalog entry point"
    output.mkdir()
    return generator(snapshot, output)


def _fixture_snapshot(tmp_path: Path) -> Path:
    records = {
        dataset: [
            _record(
                dataset,
                f"{dataset}-kept",
                "licensed",
                future_field={"deep": [None, {"unknown": [1, 2, 3]}]},
            )
        ]
        for dataset in DATASETS
    }
    records["conditions"].extend(
        [
            {"key": "technical-reject", "document": "licensed", "future": {"x": 1}},
            _record("conditions", "licensing-reject", "unlicensed"),
        ]
    )
    return _write_snapshot(
        tmp_path / "snapshot",
        records,
        [_document("licensed"), _document("unlicensed", licensed=False)],
    )


def test_inv_01_exact_dataset_inventory_is_shared_by_sync_and_ingestion(tmp_path):
    assert set(sync_open5e.ENDPOINTS) == DATASETS
    assert set(ingest_open5e._INGEST_OWNERS) == DATASETS

    snapshot = _write_snapshot(tmp_path / "snapshot", {}, [_document("licensed")])
    manifest = _generate(snapshot, tmp_path / "output")
    facts = manifest["datasets"]
    inventory = set(facts) if isinstance(facts, dict) else {item["dataset"] for item in facts}

    assert inventory == DATASETS
    assert {_dataset_facts(manifest, dataset)["file"] for dataset in DATASETS} == {
        f"{dataset}.jsonl" for dataset in DATASETS
    }


@pytest.mark.parametrize(
    ("problem", "name"),
    [
        ("missing", "weapons"),
        ("duplicate", "armor-kept"),
        ("unknown", "transports"),
    ],
)
def test_inv_01_source_corruption_names_the_missing_duplicate_or_unknown_name(
    tmp_path, problem, name
):
    snapshot = _fixture_snapshot(tmp_path)
    if problem == "missing":
        (snapshot / "weapons.json").unlink()
    elif problem == "duplicate":
        records = json.loads((snapshot / "armor.json").read_text(encoding="utf-8"))
        (snapshot / "armor.json").write_text(json.dumps(records + [records[0]]), encoding="utf-8")
    else:
        (snapshot / "transports.json").write_text("[]\n", encoding="utf-8")

    with pytest.raises(ValueError, match=name):
        _generate(snapshot, tmp_path / "output")


def test_inv_01_reconciliation_names_a_duplicate_dataset(tmp_path):
    snapshot = _fixture_snapshot(tmp_path)
    output = tmp_path / "output"
    manifest = _generate(snapshot, output)
    datasets = manifest["datasets"]
    entries = (
        [{"dataset": dataset, **facts} for dataset, facts in datasets.items()]
        if isinstance(datasets, dict)
        else list(datasets)
    )
    entries.append(dict(next(item for item in entries if item["dataset"] == "armor")))
    manifest["datasets"] = entries
    (output / "_catalog-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    reconciler = getattr(ingest_open5e, "reconcile_catalog", None)
    assert callable(reconciler), "Open5e generation lacks fail-loud reconciliation"
    with pytest.raises(ValueError, match="armor"):
        reconciler(snapshot, output)


def test_inv_02_every_source_key_is_retained_or_explicitly_rejected_once(tmp_path):
    snapshot = _fixture_snapshot(tmp_path)
    output = tmp_path / "output"

    _generate(snapshot, output)

    retained: list[str] = []
    for dataset in DATASETS:
        lines = (output / f"{dataset}.jsonl").read_text(encoding="utf-8").splitlines()
        retained.extend(json.loads(line)["source_key"] for line in lines)
    rejected = _read_rejections(output / "_rejections.json")
    rejected_keys = [record["source_key"] for record in rejected]
    upstream = {
        entry["key"]
        for dataset in DATASETS
        for entry in json.loads((snapshot / f"{dataset}.json").read_text(encoding="utf-8"))
    }

    assert retained + rejected_keys
    assert len(retained) + len(rejected_keys) == len(upstream)
    assert set(retained).isdisjoint(rejected_keys)
    assert set(retained + rejected_keys) == upstream
    assert all(
        rejection[key]
        for rejection in rejected
        for key in ("category", "reason", "dataset", "source_key", "document_key")
    )
    assert {item["category"] for item in rejected} == {"technical", "licensing"}


def test_prj_01_projection_keeps_types_residual_and_recursive_provenance(tmp_path):
    snapshot = _fixture_snapshot(tmp_path)
    output = tmp_path / "output"

    _generate(snapshot, output)
    record = json.loads((output / "conditions.jsonl").read_text(encoding="utf-8").splitlines()[0])

    assert record["name"] == "conditions conditions-kept"
    assert record["source_key"] == "conditions-kept"
    assert record["document_key"] == "licensed"
    assert record["document_version"] == "1.0"
    assert record["residual"] == {"future_field": {"deep": [None, {"unknown": [1, 2, 3]}]}}
    assert record["residual"]["future_field"]["deep"][1]["unknown"] == [1, 2, 3]


def test_lim_01_generation_has_no_entry_or_byte_cutoff_and_manifests_facts(tmp_path):
    payload = "x" * 1_100
    entries = [
        _record("armor", f"large-{index}", "licensed", future={"payload": payload})
        for index in range(2_050)
    ]
    assert len(json.dumps(entries).encode("utf-8")) > 2_000_000
    snapshot = _write_snapshot(
        tmp_path / "snapshot",
        {"armor": entries},
        [_document("licensed")],
    )
    output = tmp_path / "output"

    manifest = _generate(snapshot, output)
    generated = output / "armor.jsonl"
    facts = _dataset_facts(manifest, "armor")

    assert generated.stat().st_size > 2_000_000
    assert facts["source_count"] == 2_050
    assert facts["output_count"] == 2_050
    assert facts["line_count"] == 2_050
    assert facts["rejection_count"] == 0
    assert facts["sha256"] == hashlib.sha256(generated.read_bytes()).hexdigest()
    assert len(generated.read_text(encoding="utf-8").splitlines()) == 2_050


def test_gov_01_consultant_allowlist_consumer_and_budget_policy_is_absent():
    ingestion = ROOT / "scripts" / "ingestion"
    source = "\n".join(path.read_text(encoding="utf-8") for path in ingestion.glob("*.py"))

    assert not (ROOT / "scripts" / "ingest_species.py").exists()
    assert "from_consultant" not in source
    assert "consultant" not in source.lower()
    for obsolete in (
        "DOCUMENT_ALLOWLIST",
        "CONSUMERS",
        "MAX_BYTES",
        "MAX_ENTRIES",
        "filter_allowlisted",
    ):
        assert obsolete not in source, obsolete
    assert not hasattr(config, "MAX_BYTES")
    assert not hasattr(config, "MAX_ENTRIES")


@pytest.mark.parametrize(
    ("mutation", "diagnostic"),
    [
        ("count", "count"),
        ("key", "key"),
        ("checksum", "checksum"),
        ("attribution", "attribution"),
    ],
)
def test_rec_01_corruption_reports_first_concrete_mismatch_and_never_success(
    tmp_path, capsys, mutation, diagnostic
):
    snapshot = _fixture_snapshot(tmp_path)
    output = tmp_path / "output"
    _generate(snapshot, output)
    manifest_path = output / "_catalog-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if mutation == "count":
        _dataset_facts(manifest, "conditions")["source_count"] += 1
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    elif mutation == "key":
        catalog = output / "conditions.jsonl"
        lines = catalog.read_text(encoding="utf-8").splitlines()
        changed = json.loads(lines[0])
        changed["source_key"] = "corrupt-key"
        lines[0] = json.dumps(changed)
        catalog.write_text("\n".join(lines) + "\n", encoding="utf-8")
        _dataset_facts(manifest, "conditions")["sha256"] = hashlib.sha256(
            catalog.read_bytes()
        ).hexdigest()
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    elif mutation == "checksum":
        _dataset_facts(manifest, "armor")["sha256"] = "0" * 64
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    else:
        attribution = output / "ATTRIBUTION.md"
        attribution.write_text(
            attribution.read_text(encoding="utf-8").split("\n## ")[0] + "\n",
            encoding="utf-8",
        )

    reconciler = getattr(ingest_open5e, "reconcile_catalog", None)
    assert callable(reconciler), "Open5e generation lacks fail-loud reconciliation"
    with pytest.raises(ValueError, match=diagnostic):
        reconciler(snapshot, output)

    captured = capsys.readouterr()
    assert "success" not in (captured.out + captured.err).lower()
    assert "complete" not in (captured.out + captured.err).lower()
