from __future__ import annotations

import ast
import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOTS = (ROOT / "app", ROOT / "tests")


def _python_sources() -> list[Path]:
    return [
        path
        for root in SOURCE_ROOTS
        for path in root.rglob("*.py")
        if "__pycache__" not in path.parts
    ]


def test_placeholder_system_models_directory_is_absent():
    assert not (ROOT / "app" / "models" / "system").exists()

    forbidden = ".".join(("app", "models", "system"))
    offenders = []
    for path in _python_sources():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                modules = [node.module]
            else:
                continue
            if any(module == forbidden or module.startswith(f"{forbidden}.") for module in modules):
                offenders.append(path.relative_to(ROOT))
                break
    assert offenders == []


def test_adjudication_contracts_remain_in_schemas_without_model_dependency():
    adjudication = importlib.import_module("app.schemas.adjudication")

    assert adjudication.AdjudicationOutcome.__module__ == "app.schemas.adjudication"
    assert adjudication.AdjudicationState.__module__ == "app.schemas.adjudication"
    assert adjudication.NarratorOutcome.__module__ == "app.schemas.adjudication"
    assert adjudication.PipelineResult.__module__ == "app.schemas.adjudication"

    adjudication_source = ROOT / "app" / "schemas" / "adjudication.py"
    tree = ast.parse(adjudication_source.read_text(encoding="utf-8"))
    imported_modules = [
        node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module
    ]
    assert not any(
        module == "app.models" or module.startswith("app.models.") for module in imported_modules
    )
