"""SPEC-0018 WP-4: creatures catalog loaded once at startup, fail-soft (T-11..T-12).

No test opens a network connection or needs Ollama.
"""

import asyncio
import json
import logging
from pathlib import Path

from app.reference.creatures import Creature
from app.repos import make_default_repos
from app.services.build_services import build_services

RAW_CREATURES_PATH = Path(__file__).resolve().parents[2] / "app" / "reference" / "creatures.jsonl"


def _build():
    return build_services(make_default_repos(), enable_tool_discovery=False)


# T-11
def test_creatures_catalog_is_loaded_once_at_startup():
    raw = [
        json.loads(line)
        for line in RAW_CREATURES_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    services = _build()
    try:
        creatures = services["reference"]["creatures"]
        assert hasattr(creatures, "__len__") and hasattr(creatures, "__iter__")
        assert all(isinstance(entry, Creature) for entry in creatures)
        assert len(creatures) == len(raw)
        assert services["tool"].default_context["reference"] is services["reference"]
        assert len(services["reference"]["species"]) > 0
        assert len(services["reference"]["weapons"]) > 0
        assert len(services["reference"]["rules"]) > 0
    finally:
        asyncio.run(services["inference"].shutdown())


# T-12
def test_missing_creatures_file_is_fail_soft(tmp_path):
    from app.reference.catalogs import CatalogRuntime, CatalogRuntimeError
    import pytest
    with pytest.raises(CatalogRuntimeError):
        CatalogRuntime.from_directory(tmp_path)
