"""Read-only, audited class and subclass catalog (SPEC-0079 WP-3)."""

import json
from pathlib import Path
from typing import Any, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.reference.loader import load_entries, validate_entries
from app.services.logger import get_logger

CLASSES_PATH = Path(__file__).resolve().parent / "classes.jsonl"
logger = get_logger(__name__)


class ClassFact(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kind: Literal["hit_die", "feature"]
    value: str = Field(min_length=1)
    level: int | None = Field(default=None, ge=1, le=20)

    @model_validator(mode="after")
    def _check_fact_shape(self) -> Self:
        if self.kind == "hit_die" and self.value not in {"D6", "D8", "D10", "D12"}:
            raise ValueError("unsupported hit die fact")
        if self.kind == "hit_die" and self.level is not None:
            raise ValueError("hit die facts cannot have a level")
        if self.kind == "feature" and self.level is None:
            raise ValueError("feature facts require a level")
        return self


class ClassCatalogEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    name: str = Field(min_length=1)
    edition: Literal["5e", "5.5e"] | None = None
    source: str = Field(min_length=1)
    publisher: str | None = None
    third_party: bool
    source_key: str = Field(min_length=1)
    document_key: str = ""
    document_version: str | None = None
    residual: dict[str, Any] = Field(default_factory=dict)
    parent_id: str | None = Field(default=None, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    facts: list[ClassFact] = Field(default_factory=list)
    description: str = ""
    caster_type: str | None = None
    hit_dice: str | None = None
    primary_abilities: list[str | dict[str, Any]] = Field(default_factory=list)
    saving_throws: list[str | dict[str, Any]] = Field(default_factory=list)
    features: list[dict[str, Any]] = Field(default_factory=list)
    subclass_of: dict[str, Any] | None = None

    @model_validator(mode="after")
    def _check_mandatory_facts(self) -> Self:
        if not self.facts:
            return self
        if self.parent_id is None:
            if not any(fact.kind == "hit_die" for fact in self.facts):
                raise ValueError("parent classes require a hit_die fact")
            if not any(fact.kind == "feature" for fact in self.facts):
                raise ValueError("parent classes require a levelled feature")
        elif any(fact.kind == "hit_die" for fact in self.facts):
            raise ValueError("subclasses cannot have a hit_die fact")
        elif not any(fact.kind == "feature" for fact in self.facts):
            raise ValueError("subclasses require a levelled feature")
        return self


def load_classes(path: Path | str = CLASSES_PATH) -> list[ClassCatalogEntry]:
    """Load valid class records and omit any subclass whose parent is unavailable."""
    entries = load_entries(path, ClassCatalogEntry, "classes", logger)
    parent_ids = {entry.id for entry in entries if entry.parent_id is None}
    classes: list[ClassCatalogEntry] = []
    for index, entry in enumerate(entries):
        if entry.parent_id is not None and entry.parent_id not in parent_ids:
            logger.warning(
                "reference.entry_dropped",
                extra={"dataset": "classes", "index": index, "reason": "invalid_parent"},
            )
            continue
        classes.append(entry)
    return classes


def validate_classes_catalog(path: Path | str = CLASSES_PATH) -> list[ClassCatalogEntry]:
    """Strictly validate the committed catalog for CI, including all parent links."""
    try:
        candidate = Path(path)
        if candidate.suffix == ".jsonl":
            raw = [json.loads(line) for line in candidate.read_text(encoding="utf-8").splitlines()]
        else:
            raw = json.loads(candidate.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        raise ValueError("classes catalog is missing, unreadable, or invalid JSON") from exc

    entries = validate_entries(raw, ClassCatalogEntry, "classes")
    by_id = {entry.id: entry for entry in entries}
    for index, entry in enumerate(entries):
        if entry.parent_id is None:
            continue
        parent = by_id.get(entry.parent_id)
        if parent is None or parent.parent_id is not None:
            raise ValueError(f"classes entry {index} has an invalid parent link")
    return entries
