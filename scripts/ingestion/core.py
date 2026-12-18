"""Shared normalization and lossless projection for Open5e catalogs."""

import re
from collections.abc import Mapping

_NON_SLUG = re.compile(r"[^a-z0-9]+")
_ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _slug(text: str) -> str:
    return _NON_SLUG.sub("-", text.lower()).strip("-")


def source_key(dataset: str, raw: Mapping[str, object]) -> str:
    value = raw.get("key")
    if isinstance(value, str) and value:
        return value
    if dataset == "sections":
        slug = raw.get("slug")
        document = raw.get("document__slug")
        if isinstance(slug, str) and slug and isinstance(document, str) and document:
            return f"{document}_{slug}"
    raise ValueError(f"{dataset} record has a missing or invalid source key")


def document_key(dataset: str, raw: Mapping[str, object]) -> str:
    document = raw.get("document")
    if isinstance(document, str) and document:
        return document
    if isinstance(document, Mapping):
        key = document.get("key")
        if isinstance(key, str) and key:
            return key
    if dataset == "sections":
        key = raw.get("document__slug")
        if key == "wotc-srd":
            return "srd-2014"
        if isinstance(key, str) and key:
            return key
    raise ValueError(f"{dataset} record {source_key(dataset, raw)!r} has no document link")


def _assign_ids(records: list[dict], reserved: dict[str, str], overlay_ids: set[str]) -> None:
    """Assign deterministic ids, retaining published source-key reservations."""
    claimed = set(overlay_ids)
    for record in records:
        if record["source_key"] in reserved:
            record["id"] = reserved[record["source_key"]]
            claimed.add(record["id"])

    for record in records:
        if record.get("id") is not None:
            continue
        base = record["slug"]
        candidate = base
        suffix = 2
        while candidate in claimed:
            candidate = f"{base}-{suffix}"
            suffix += 1
        record["id"] = candidate
        claimed.add(candidate)


def lossless_residual(raw: Mapping[str, object], dataset: str) -> dict:
    """Keep every non-provenance input field, including transformed nested values."""
    structural = {
        "key",
        "name",
        "document",
        "document__slug",
        "document__title",
        "document__license_url",
        "document__url",
    }
    if dataset == "sections":
        structural.add("slug")
    return {key: value for key, value in raw.items() if key not in structural}
