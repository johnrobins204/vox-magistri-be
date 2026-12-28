"""SPEC-0088 WP-2 governance: complete JSONL inventory without cutoffs."""

import hashlib
import json
from pathlib import Path

import pytest

from scripts.ingestion import config, open5e

ROOT = Path(__file__).resolve().parents[2]
REFERENCE_DIR = ROOT / "app" / "reference"
SCRIPTS_DIR = ROOT / "scripts"


def _manifest() -> dict:
    return json.loads((REFERENCE_DIR / config.CATALOG_MANIFEST_FILE).read_text())


def test_t24_glob_has_exact_complete_jsonl_inventory():
    assert {path.name for path in REFERENCE_DIR.glob("*.jsonl")} == {
        *(f"{dataset}.jsonl" for dataset in config.DATASETS),
        "creature_narratives.jsonl",
    }


@pytest.mark.parametrize("dataset", config.DATASETS)
def test_t24_committed_reference_file_has_manifest_facts_without_cutoffs(dataset):
    path = REFERENCE_DIR / f"{dataset}.jsonl"
    facts = _manifest()["datasets"][dataset]
    lines = path.read_text(encoding="utf-8").splitlines()

    assert facts["output_count"] == len(lines)
    assert facts["line_count"] == len(lines)
    assert facts["source_count"] == facts["output_count"] + facts["rejection_count"]
    assert facts["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()


def test_large_checked_in_catalogs_have_no_entry_or_byte_cutoff():
    assert (REFERENCE_DIR / "creatures.jsonl").stat().st_size > 2_000_000
    assert _manifest()["datasets"]["creatures"]["output_count"] > 2_000


def test_committed_catalog_reconciles_to_available_snapshots():
    if not (config.SNAPSHOT_DIR / config.DOCUMENTS_FILE).exists():
        pytest.skip("local Open5e snapshots unavailable")

    open5e.reconcile_catalog(config.SNAPSHOT_DIR, REFERENCE_DIR)


def test_obsolete_json_outputs_and_consultant_generator_are_absent():
    for dataset in config.DATASETS:
        assert not (REFERENCE_DIR / f"{dataset}.json").exists()
    assert not (SCRIPTS_DIR / "ingest_species.py").exists()


def test_ingestion_source_has_no_obsolete_policy_or_consultant_path():
    source = "\n".join(
        path.read_text(encoding="utf-8") for path in (SCRIPTS_DIR / "ingestion").glob("*.py")
    )
    assert "from_consultant" not in source
    assert "consultant" not in source.lower()
    for obsolete in (
        "DOCUMENT_ALLOWLIST",
        "CONSUMERS",
        "MAX_BYTES",
        "MAX_ENTRIES",
        "filter_allowlisted",
    ):
        assert obsolete not in source


def test_only_sync_script_owns_open5e_network_boundary():
    owners = []
    for path in SCRIPTS_DIR.rglob("*.py"):
        source = path.read_text(encoding="utf-8")
        if "import httpx" in source or "from httpx" in source:
            owners.append(path.relative_to(ROOT).as_posix())
    assert owners == ["scripts/sync_open5e.py"]


def test_ingestion_facade_does_not_contain_domain_projection_data():
    source = (SCRIPTS_DIR / "ingestion" / "open5e.py").read_text(encoding="utf-8")
    for domain_name in ("AUDITED_CLASS_FACTS", "CANDIDATE_CREATURE_FIELDS"):
        assert domain_name not in source
