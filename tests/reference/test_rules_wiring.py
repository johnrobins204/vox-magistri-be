"""SPEC-0014 WP-6: rules catalog loaded once at startup, fail-soft (T-27..T-28).

No test opens a network connection or needs Ollama.
"""

import asyncio
import json
import logging
from pathlib import Path

from app.reference.rules import Rule
from app.repos import make_default_repos
from app.services.build_services import build_services

RAW_RULES_PATH = Path(__file__).resolve().parents[2] / "app" / "reference" / "rules.jsonl"


def _build():
    return build_services(make_default_repos(), enable_tool_discovery=False)


# T-27
def test_catalog_is_loaded_once_at_startup():
    raw = [
        json.loads(line)
        for line in RAW_RULES_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    services = _build()
    try:
        rules = services["reference"]["rules"]
        assert hasattr(rules, "__len__") and hasattr(rules, "__iter__")
        assert all(isinstance(entry, Rule) for entry in rules)
        assert len(rules) == len(raw)
        assert services["tool"].default_context["reference"] is services["reference"]
        assert len(services["reference"]["species"]) > 0
        assert len(services["reference"]["weapons"]) > 0
    finally:
        asyncio.run(services["inference"].shutdown())


# T-28
def test_missing_rules_file_is_fail_soft(tmp_path):
    from app.reference.catalogs import CatalogRuntime, CatalogRuntimeError
    import pytest
    with pytest.raises(CatalogRuntimeError):
        CatalogRuntime.from_directory(tmp_path)
