#!/usr/bin/env python3
"""Build audited, read-only creature narrative artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, ValidationError, field_validator

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUTS_DIR = ROOT / "outputs"
DEFAULT_CATALOG_PATH = ROOT / "app" / "reference" / "creatures.jsonl"
DEFAULT_ARTIFACT_PATH = ROOT / "app" / "reference" / "creature_narratives.jsonl"
DEFAULT_INDEX_PATH = ROOT / "app" / "reference" / "_creature-narratives-index.json"
SOURCE_SUFFIX = "_compendium_v1.json"


class AuditEvidence(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    forbidden_hits: list[str]
    second_person_hits: list[str]
    mechanics_leaks: list[str]


class StoredMessage(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    role: str
    content: str


class NarrativeSource(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    model: str
    template: str
    creature: str
    attempts: int
    messages: list[StoredMessage]
    audit: AuditEvidence
    response: str

    @field_validator("creature", "response")
    @classmethod
    def require_nonempty(cls, value: str) -> str:
        if not value:
            raise ValueError("must not be empty")
        return value


class CatalogCreature(BaseModel):
    model_config = ConfigDict(extra="ignore", strict=True)

    id: str
    name: str
    source_key: str
    source: str | None = None
    publisher: str | None = None
    document_key: str | None = None
    document_version: str | None = None

    @field_validator("id", "name", "source_key")
    @classmethod
    def require_nonempty(cls, value: str) -> str:
        if not value:
            raise ValueError("must not be empty")
        return value


def _compact_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def _load_sources(outputs_dir: Path) -> dict[str, tuple[Path, NarrativeSource]]:
    if not outputs_dir.is_dir():
        raise ValueError(f"outputs directory does not exist: {outputs_dir}")

    loaded: dict[str, tuple[Path, NarrativeSource]] = {}
    for path in sorted(outputs_dir.glob(f"*{SOURCE_SUFFIX}")):
        source_key = path.name[: -len(SOURCE_SUFFIX)]
        if not source_key:
            raise ValueError(f"invalid narrative source filename: {path.name}")
        try:
            source = NarrativeSource.model_validate_json(path.read_text(encoding="utf-8"))
        except (ValidationError, ValueError) as exc:
            raise ValueError(f"invalid narrative source {path.name}: {exc}") from exc
        loaded[source_key] = (path, source)
    return loaded


def _load_catalog(path: Path) -> list[CatalogCreature]:
    rows: list[CatalogCreature] = []
    seen_ids: set[str] = set()
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line:
            continue
        try:
            row = CatalogCreature.model_validate_json(line)
        except (ValidationError, ValueError) as exc:
            raise ValueError(
                f"invalid creature catalog row {path.name}:{line_number}: {exc}"
            ) from exc
        if row.id in seen_ids:
            raise ValueError(f"duplicate creature id in {path.name}: {row.id}")
        seen_ids.add(row.id)
        rows.append(row)
    return rows


def _provenance(creature: CatalogCreature) -> dict[str, Any]:
    return {
        "document_key": creature.document_key,
        "document_version": creature.document_version,
        "id": creature.id,
        "name": creature.name,
        "publisher": creature.publisher,
        "source": creature.source,
        "source_key": creature.source_key,
    }


def _index_item(
    creature: CatalogCreature,
    *,
    state: str,
    reason: str | None,
    evidence: dict[str, Any],
) -> dict[str, Any]:
    return {
        **_provenance(creature),
        "evidence": evidence,
        "reason": reason,
        "state": state,
    }


def _unmapped_item(
    source_key: str,
    source: NarrativeSource,
    source_file: str,
    *,
    reason: str,
    catalog_matches: list[CatalogCreature],
) -> dict[str, Any]:
    evidence: dict[str, Any] = {"creature_name": source.creature}
    if catalog_matches:
        evidence["catalog_ids"] = sorted(row.id for row in catalog_matches)
    return {
        "document_key": None,
        "document_version": None,
        "evidence": evidence,
        "id": None,
        "name": source.creature,
        "publisher": None,
        "reason": reason,
        "source": None,
        "source_file": source_file,
        "source_key": source_key,
        "state": "unavailable",
    }


def _render(
    sources: dict[str, tuple[Path, NarrativeSource]],
    catalog: list[CatalogCreature],
) -> tuple[bytes, bytes]:
    by_source_key: dict[str, list[CatalogCreature]] = defaultdict(list)
    by_name: dict[str, list[CatalogCreature]] = defaultdict(list)
    for creature in catalog:
        by_source_key[creature.source_key].append(creature)
        by_name[creature.name].append(creature)

    records: list[tuple[dict[str, Any], str]] = []
    index_items: list[dict[str, Any]] = []
    consumed_sources: set[str] = set()

    for creature in sorted(catalog, key=lambda row: row.id):
        catalog_matches = by_source_key[creature.source_key]
        match = sources.get(creature.source_key)
        if len(catalog_matches) != 1:
            index_items.append(
                _index_item(
                    creature,
                    state="unavailable",
                    reason="ambiguous_catalog_mapping",
                    evidence={
                        "catalog_ids": sorted(row.id for row in catalog_matches),
                        "source_key": creature.source_key,
                    },
                )
            )
            if match is not None:
                consumed_sources.add(creature.source_key)
            continue
        if match is None:
            index_items.append(
                _index_item(
                    creature,
                    state="unavailable",
                    reason="missing_narrative_source",
                    evidence={"source_key": creature.source_key},
                )
            )
            continue

        path, source = match
        consumed_sources.add(creature.source_key)
        audit = source.audit.model_dump()
        if source.creature != creature.name:
            index_items.append(
                _index_item(
                    creature,
                    state="unavailable",
                    reason="catalog_name_mismatch",
                    evidence={
                        "catalog_name": creature.name,
                        "source_name": source.creature,
                    },
                )
            )
            continue

        item = _index_item(
            creature,
            state="clean" if not any(audit.values()) else "needs_review",
            reason=None if not any(audit.values()) else "audit_hits",
            evidence=audit,
        )
        item.update(
            {
                "model": source.model,
                "source_file": path.name,
                "template": source.template,
            }
        )
        if any(audit.values()):
            index_items.append(item)
            continue

        item["line"] = len(records) + 1
        record = {
            **_provenance(creature),
            "audit": audit,
            "messages": [message.model_dump() for message in source.messages],
            "model": source.model,
            "narrative": source.response,
            "source_file": path.name,
            "template": source.template,
        }
        line = _compact_json(record)
        item["line_sha256"] = hashlib.sha256(line.encode("utf-8")).hexdigest()
        records.append((record, line))
        index_items.append(item)

    for source_key in sorted(sources.keys() - consumed_sources):
        path, source = sources[source_key]
        catalog_matches = by_name.get(source.creature, [])
        reason = (
            "ambiguous_creature_name" if len(catalog_matches) > 1 else "missing_catalog_mapping"
        )
        index_items.append(
            _unmapped_item(
                source_key,
                source,
                path.name,
                reason=reason,
                catalog_matches=catalog_matches,
            )
        )

    artifact_bytes = (("\n".join(line for _, line in records) + "\n") if records else "").encode()
    manifest = {
        "items": index_items,
        "jsonl": "creature_narratives.jsonl",
        "jsonl_sha256": hashlib.sha256(artifact_bytes).hexdigest(),
        "record_count": len(records),
        "schema_version": 1,
    }
    return artifact_bytes, (_compact_json(manifest) + "\n").encode("utf-8")


def _replace_pair(
    artifact_path: Path, artifact_bytes: bytes, index_path: Path, index_bytes: bytes
) -> None:
    staged: list[tuple[Path, Path]] = []
    try:
        for target, content in (
            (artifact_path, artifact_bytes),
            (index_path, index_bytes),
        ):
            target.parent.mkdir(parents=True, exist_ok=True)
            descriptor, name = tempfile.mkstemp(
                dir=target.parent, prefix=f".{target.name}.", suffix=".tmp"
            )
            temporary = Path(name)
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(content)
            os.chmod(temporary, 0o644)
            staged.append((temporary, target))
        for temporary, target in staged:
            os.replace(temporary, target)
    finally:
        for temporary, _ in staged:
            temporary.unlink(missing_ok=True)


def build_creature_narratives(
    outputs_dir: Path,
    catalog_path: Path,
    artifact_path: Path,
    index_path: Path,
) -> None:
    """Validate and deterministically replace both narrative artifacts."""
    sources = _load_sources(Path(outputs_dir))
    catalog = _load_catalog(Path(catalog_path))
    artifact_bytes, index_bytes = _render(sources, catalog)
    _replace_pair(Path(artifact_path), artifact_bytes, Path(index_path), index_bytes)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build clean creature narrative JSONL and its audit-state index."
    )
    parser.add_argument("--outputs-dir", type=Path, default=DEFAULT_OUTPUTS_DIR)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG_PATH)
    parser.add_argument("--artifact", type=Path, default=DEFAULT_ARTIFACT_PATH)
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX_PATH)
    args = parser.parse_args()
    build_creature_narratives(
        args.outputs_dir,
        args.catalog,
        args.artifact,
        args.index,
    )


if __name__ == "__main__":
    main()
