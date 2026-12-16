"""SPEC-0012 WP-3: CI budget, no-dropped-entries and no-runtime-upstream checks.

OPEN5E_MODELS registers each open5e-ingested dataset with its model. WP-4 adds weapons.
"""

import ast
import hashlib
import importlib
import importlib.util
import json
import logging
import shutil
from pathlib import Path

import pytest

from scripts.ingestion import backgrounds, classes, creatures, rules_conditions, weapons

ROOT = Path(__file__).resolve().parents[2]
APP_DIR = ROOT / "app"
REFERENCE_DIR = APP_DIR / "reference"
SCRIPTS_DIR = ROOT / "scripts"
MAX_BYTES = 2_000_000
MAX_ENTRIES = 2_000
FORBIDDEN_IMPORTS = {"scripts", "sync_open5e", "ingest_open5e"}
UPSTREAM_HOST = b"api.open5e.com"
LEGACY_INGEST_MODULE = b"scripts.ingest_open5e"
LEGACY_INGEST_NAME = "ingest_open5e"
FOCUSED_INGESTION_MODULES = {
    "armor.py",
    "attribution.py",
    "backgrounds.py",
    "classes.py",
    "config.py",
    "core.py",
    "creatures.py",
    "feats.py",
    "io.py",
    "magicitems.py",
    "rules_conditions.py",
    "sections.py",
    "spells.py",
    "weapons.py",
}
GENERATED_DATASETS = ("backgrounds", "weapons", "creatures", "classes", "rules", "conditions")
GENERATED_DATASET_BASELINES = tuple(
    dataset for dataset in GENERATED_DATASETS if (REFERENCE_DIR / f"{dataset}.json").exists()
)
GENERATED_SUPPORT_FILES = ("ATTRIBUTION.md", "LICENSE-OGL.txt")
RULES_BYTE_BASELINE = "d8f1a4ba4a46f7a0f942ff845de4e7406dbfc1b556a9ceb4ab10d0c8c4a0caf2"
OPEN5E_DOMAIN_FUNCTIONS = {
    "_action_item",
    "_action_lists",
    "_assign_ids",
    "_class_document_key",
    "_creature_fields",
    "_creature_value",
    "_description",
    "_flatten",
    "_id_candidates",
    "_license_text",
    "_load_documents",
    "_load_overlays",
    "_load_reserved",
    "_non_null",
    "_ogl_documents",
    "_positive_ints",
    "_rank",
    "_read_sections",
    "_render_section",
    "_slug",
    "_usage_label",
    "_validate_class_document",
    "_weapon_fields",
    "build_class_catalog",
    "build_records",
    "check_budget",
    "filter_allowlisted",
    "ingest",
    "ingest_classes",
    "measure",
    "measure_projection",
    "render",
    "resolve_documents",
    "write_attribution",
}

OPEN5E_MODELS: dict[str, tuple[str, str]] = {
    "armor": ("app.reference.armor", "Armor"),
    "backgrounds": ("app.reference.backgrounds", "Background"),
    "conditions": ("app.reference.conditions", "Condition"),
    "creatures": ("app.reference.creatures", "Creature"),
    "feats": ("app.reference.feats", "Feat"),
    "magicitems": ("app.reference.magicitems", "MagicItem"),
    "rules": ("app.reference.rules", "Rule"),
    "sections": ("app.reference.sections", "Section"),
    "spells": ("app.reference.spells", "Spell"),
    "weapons": ("app.reference.weapons", "Weapon"),
}

REFERENCE_FILES = sorted(REFERENCE_DIR.glob("*.json"))


def _entry_count(path: Path) -> int:
    return len(json.loads(path.read_text(encoding="utf-8")))


def _ingest_generated_dataset(dataset: str, snapshot_dir: Path, output: Path) -> int:
    if dataset == "backgrounds":
        return backgrounds.ingest(snapshot_dir, output)
    if dataset == "classes":
        return classes.ingest_classes(snapshot_dir, output)
    if dataset == "creatures":
        return creatures.ingest(snapshot_dir, output)
    if dataset in rules_conditions.DATASETS:
        return rules_conditions.ingest(dataset, snapshot_dir, output)
    if dataset == "weapons":
        return weapons.ingest(snapshot_dir, output)
    raise AssertionError(f"unexpected generated dataset {dataset!r}")


def test_t24_glob_is_non_empty_and_includes_species():
    names = {p.name for p in REFERENCE_FILES}

    assert REFERENCE_FILES
    assert "species.json" in names


@pytest.mark.parametrize("path", REFERENCE_FILES, ids=lambda p: p.name)
def test_t24_committed_reference_file_is_within_budget(path):
    assert path.stat().st_size <= MAX_BYTES
    assert _entry_count(path) <= MAX_ENTRIES


@pytest.mark.parametrize(
    "dataset",
    list(OPEN5E_MODELS) or [pytest.param(None, marks=pytest.mark.skip(reason="none committed"))],
    ids=lambda d: d or "none-committed",
)
def test_t25_open5e_file_drops_no_entries(dataset, caplog):
    loader = importlib.import_module("app.reference.loader")
    module_name, model_name = OPEN5E_MODELS[dataset]
    model = getattr(importlib.import_module(module_name), model_name)
    path = REFERENCE_DIR / f"{dataset}.json"
    raw = json.loads(path.read_text(encoding="utf-8"))

    with caplog.at_level(logging.WARNING):
        loaded = loader.load_entries(path, model, dataset)

    assert len(loaded) == len(raw)
    assert not [r for r in caplog.records if r.levelno >= logging.WARNING]


# SPEC-0018 T-9: the committed creatures catalog is present and within budget.
def test_t9_creatures_file_is_committed_and_within_budget():
    path = REFERENCE_DIR / "creatures.json"

    assert path in REFERENCE_FILES
    assert path.stat().st_size <= MAX_BYTES
    assert 1 <= _entry_count(path) <= MAX_ENTRIES


def test_classes_file_is_committed_and_within_budget():
    path = REFERENCE_DIR / "classes.json"

    assert path in REFERENCE_FILES
    assert path.stat().st_size <= MAX_BYTES
    assert _entry_count(path) == 24


# SPEC-0014 T-24: the committed rules catalog is present and within budget.
def test_t24_rules_file_is_committed_and_within_budget():
    path = REFERENCE_DIR / "rules.json"

    assert path in REFERENCE_FILES
    assert path.stat().st_size <= MAX_BYTES
    assert 1 <= _entry_count(path) <= MAX_ENTRIES


def test_t26_no_file_under_app_names_the_upstream_host():
    offenders = [
        str(path.relative_to(ROOT))
        for path in APP_DIR.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and UPSTREAM_HOST in path.read_bytes()
    ]

    assert offenders == []


def test_t26_no_app_module_imports_scripts():
    offenders = []
    for path in APP_DIR.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            else:
                continue
            if any(name.split(".")[0] in FORBIDDEN_IMPORTS for name in names):
                offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}")

    assert offenders == []


def test_bnd_01_ingestion_package_is_canonical_without_legacy_module():
    package = importlib.import_module("scripts.ingestion")
    generator = importlib.import_module("scripts.ingestion.open5e")

    assert (SCRIPTS_DIR / "ingestion" / "__init__.py").is_file()
    assert (SCRIPTS_DIR / "ingestion" / "open5e.py").is_file()
    assert not (SCRIPTS_DIR / "ingest_open5e.py").exists()
    assert not hasattr(package, "ingest_open5e")
    assert importlib.util.find_spec("scripts.ingest_open5e") is None
    assert generator.__name__ == "scripts.ingestion.open5e"


def test_bnd_02_no_legacy_alias_or_runtime_coupling_remains():
    offenders = []
    for path in SCRIPTS_DIR.rglob("*.py"):
        source = path.read_bytes()
        if LEGACY_INGEST_MODULE in source or b"sys.modules" in source or b"sys.path" in source:
            offenders.append(str(path.relative_to(ROOT)))
        tree = ast.parse(source, filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                if any(alias.asname == LEGACY_INGEST_NAME for alias in node.names):
                    offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}")
            elif isinstance(node, ast.ImportFrom):
                if node.module == "scripts.ingest_open5e" or any(
                    alias.name == LEGACY_INGEST_NAME or alias.asname == LEGACY_INGEST_NAME
                    for alias in node.names
                ):
                    offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}")
            elif (
                isinstance(node, ast.Assign)
                and any(
                    isinstance(target, ast.Name) and target.id == LEGACY_INGEST_NAME
                    for target in node.targets
                )
            ) or (
                isinstance(node, ast.AnnAssign)
                and isinstance(node.target, ast.Name)
                and node.target.id == LEGACY_INGEST_NAME
            ):
                offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}")

    assert sorted(set(offenders)) == []
    for path in APP_DIR.rglob("*.py"):
        source = path.read_text(encoding="utf-8")
        assert "scripts.ingestion" not in source


def test_bnd_02_generator_is_offline_and_sync_script_owns_network():
    generator = (SCRIPTS_DIR / "ingestion" / "open5e.py").read_bytes()
    sync = (SCRIPTS_DIR / "sync_open5e.py").read_bytes()

    assert UPSTREAM_HOST not in generator
    assert b"import httpx" not in generator
    assert b"from httpx" not in generator
    assert b"import requests" not in generator
    assert b"from requests" not in generator
    assert UPSTREAM_HOST in sync


def test_dom_01_focused_ingestion_modules_exist_without_package_exports():
    package_dir = SCRIPTS_DIR / "ingestion"
    expected = FOCUSED_INGESTION_MODULES | {"__init__.py", "open5e.py"}

    assert {path.name for path in package_dir.glob("*.py")} == expected
    package_tree = ast.parse((package_dir / "__init__.py").read_text(encoding="utf-8"))
    assert all(
        isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
        for node in package_tree.body
    )


def test_dom_02_open5e_defines_only_cli_and_dispatch_helpers():
    tree = ast.parse(
        (SCRIPTS_DIR / "ingestion" / "open5e.py").read_text(encoding="utf-8"),
        filename="scripts/ingestion/open5e.py",
    )
    functions = {
        node.name for node in tree.body if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assignments = {
        target.id
        for node in tree.body
        if isinstance(node, ast.Assign | ast.AnnAssign)
        for target in (node.targets if isinstance(node, ast.Assign) else [node.target])
        if isinstance(target, ast.Name)
    }

    assert functions.isdisjoint(OPEN5E_DOMAIN_FUNCTIONS)
    assert assignments.isdisjoint(
        {
            "AUDITED_CLASS_FACTS",
            "CANDIDATE_CREATURE_FIELDS",
            "DOCUMENT_ALLOWLIST",
            "PROJECTION",
        }
    )
    unexpected = {
        name
        for name in functions - {"main"}
        if not name.startswith(("_parse_", "_dispatch_", "_report_"))
    }
    assert unexpected == set()


def test_dom_03_focused_modules_do_not_import_open5e_facade():
    offenders = []
    package_dir = SCRIPTS_DIR / "ingestion"
    for path in sorted(package_dir.glob("*.py")):
        if path.name == "open5e.py":
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                imports = [node.module or ""]
            else:
                continue
            if "scripts.ingestion.open5e" in imports:
                offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}")

    assert offenders == []


def test_dom_04_creature_domain_is_owned_by_creatures_module():
    package_dir = SCRIPTS_DIR / "ingestion"
    owner_tree = ast.parse(
        (package_dir / "creatures.py").read_text(encoding="utf-8"),
        filename="scripts/ingestion/creatures.py",
    )
    facade_tree = ast.parse(
        (package_dir / "open5e.py").read_text(encoding="utf-8"),
        filename="scripts/ingestion/open5e.py",
    )

    owner_functions = {
        node.name
        for node in owner_tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    facade_functions = {
        node.name
        for node in facade_tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    owner_assignments = {
        target.id
        for node in owner_tree.body
        if isinstance(node, ast.Assign | ast.AnnAssign)
        for target in (node.targets if isinstance(node, ast.Assign) else [node.target])
        if isinstance(target, ast.Name)
    }
    facade_assignments = {
        target.id
        for node in facade_tree.body
        if isinstance(node, ast.Assign | ast.AnnAssign)
        for target in (node.targets if isinstance(node, ast.Assign) else [node.target])
        if isinstance(target, ast.Name)
    }

    creature_functions = {"_action_item", "_action_lists", "_creature_value", "_usage_label"}
    creature_assignments = {"CANDIDATE_CREATURE_FIELDS", "PROJECTION"}
    assert creature_functions <= owner_functions
    assert creature_assignments <= owner_assignments
    assert creature_functions.isdisjoint(facade_functions)
    assert creature_assignments.isdisjoint(facade_assignments)


def test_dom_03_only_sync_script_owns_upstream_network_boundary():
    owners = []
    for path in sorted(SCRIPTS_DIR.rglob("*.py")):
        source = path.read_bytes()
        if (
            UPSTREAM_HOST in source
            or b"import httpx" in source
            or b"from httpx" in source
            or b"import requests" in source
            or b"from requests" in source
        ):
            owners.append(path.relative_to(ROOT).as_posix())

    assert owners == ["scripts/sync_open5e.py"]


@pytest.mark.parametrize("dataset", GENERATED_DATASET_BASELINES)
def test_bytes_01_dataset_regeneration_matches_checked_in_bytes(dataset, tmp_path):
    snapshot = SCRIPTS_DIR.parent / "dnd_data" / f"{dataset}.json"
    if not snapshot.exists():
        pytest.skip(f"local open5e snapshot unavailable: {snapshot.name}")
    committed = REFERENCE_DIR / f"{dataset}.json"

    baseline = committed.read_bytes()
    output = tmp_path / committed.name
    shutil.copyfile(committed, output)

    _ingest_generated_dataset(dataset, snapshot.parent, output)

    if dataset == "rules":
        assert hashlib.sha256(baseline).hexdigest() == RULES_BYTE_BASELINE
        committed_records = json.loads(baseline)
        projected_records = [
            {key: value for key, value in record.items() if key != "vector"}
            for record in committed_records
        ]
        assert all(len(record["vector"]) == 768 for record in committed_records)
        assert json.loads(output.read_bytes()) == projected_records
    else:
        assert output.read_bytes() == baseline


def test_bytes_01_support_file_regeneration_matches_checked_in_bytes(tmp_path):
    snapshot_dir = ROOT / "dnd_data"
    documents = snapshot_dir / "_documents.json"
    if not documents.exists():
        pytest.skip(f"local open5e snapshot unavailable: {documents.name}")

    baselines = {
        name: (REFERENCE_DIR / name).read_bytes()
        for name in GENERATED_SUPPORT_FILES
        if (REFERENCE_DIR / name).exists()
    }
    for name, content in baselines.items():
        (tmp_path / name).write_bytes(content)
    for dataset in GENERATED_DATASETS:
        committed = REFERENCE_DIR / f"{dataset}.json"
        snapshot = snapshot_dir / committed.name
        if not committed.exists():
            continue
        if not snapshot.exists():
            pytest.skip(f"local open5e snapshot unavailable: {snapshot.name}")
        shutil.copyfile(committed, tmp_path / committed.name)

    for dataset in sorted(GENERATED_DATASETS):
        if (tmp_path / f"{dataset}.json").exists():
            _ingest_generated_dataset(dataset, snapshot_dir, tmp_path / f"{dataset}.json")

    for name, baseline in baselines.items():
        assert (tmp_path / name).read_bytes() == baseline
