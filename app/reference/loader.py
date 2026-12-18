# reference/loader.py
"""
Shared fail-soft compatibility loader for legacy current-Python consumers.

Runtime paging uses ``catalogs.CatalogRuntime``. This helper remains for explicit full-list
consumers and accepts both the retired JSON arrays and generated JSONL.
"""

import json
import logging
from pathlib import Path
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from app.services.logger import get_logger

T = TypeVar("T", bound=BaseModel)

_default_logger = get_logger(__name__)


def load_entries(
    path: Path | str,
    model: type[T],
    dataset: str,
    logger: logging.Logger = _default_logger,
) -> list[T]:
    try:
        candidate = Path(path)
        if candidate.suffix == ".jsonl":
            data = [json.loads(line) for line in candidate.read_text(encoding="utf-8").splitlines()]
        else:
            data = json.loads(candidate.read_text(encoding="utf-8"))
    except FileNotFoundError:
        reason = "missing"
    except (OSError, UnicodeDecodeError):
        reason = "unreadable"
    except ValueError:
        reason = "invalid_json"
    else:
        if isinstance(data, list):
            return _validate_entries(data, model, dataset, logger)
        reason = "not_list"
    logger.warning("reference.unavailable", extra={"dataset": dataset, "reason": reason})
    return []


def validate_entries(data: object, model: type[T], dataset: str) -> list[T]:
    """Validate a complete catalog for CI; unlike load_entries(), never drops bad rows."""
    if not isinstance(data, list):
        raise ValueError(f"{dataset} catalog must be a JSON array")

    entries: list[T] = []
    seen_ids: set[str] = set()
    for index, raw in enumerate(data):
        try:
            entry = model.model_validate(raw)
        except ValidationError as exc:
            raise ValueError(f"{dataset} entry {index} is invalid") from exc
        if entry.id in seen_ids:
            raise ValueError(f"{dataset} entry {index} has a duplicate id")
        seen_ids.add(entry.id)
        entries.append(entry)
    return entries


def _validate_entries(data: list, model: type[T], dataset: str, logger: logging.Logger) -> list[T]:
    entries: list[T] = []
    seen_ids: set[str] = set()
    for index, raw in enumerate(data):
        try:
            entry = model.model_validate(raw)
        except ValidationError:
            logger.warning(
                "reference.entry_dropped",
                extra={"dataset": dataset, "index": index, "reason": "invalid"},
            )
            continue
        if entry.id in seen_ids:
            logger.warning(
                "reference.entry_dropped",
                extra={"dataset": dataset, "index": index, "reason": "duplicate_id"},
            )
            continue
        seen_ids.add(entry.id)
        entries.append(entry)
    return entries
