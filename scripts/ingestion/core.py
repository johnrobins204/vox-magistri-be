"""Shared normalization, id, rendering and budget policy for Open5e ingestion."""

import json
import re
from collections.abc import Callable

from app.constants import RULES
from app.services.logger import get_logger
from scripts.ingestion import config

_NON_SLUG = re.compile(r"[^a-z0-9]+")
_ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
_SPEED_FIELDS = ("walk", "burrow", "climb", "fly", "swim")
_SENSE_FIELDS = ("blindsight", "darkvision", "tremorsense", "truesight")
_ACTION_LISTS = {
    "ACTION": "actions",
    "BONUS_ACTION": "bonus_actions",
    "REACTION": "reactions",
    "LEGENDARY_ACTION": "legendary_actions",
}

log = get_logger(__name__)


def _slug(text: str) -> str:
    return _NON_SLUG.sub("-", text.lower()).strip("-")


def _description(raw: dict, document_key: str) -> str:
    for block in raw.get("descriptions", []):
        if block["document"]["key"] == document_key:
            return block["desc"]
    raise ValueError(f"no description for {raw['key']!r} in document {document_key!r}")


def _weapon_fields(raw: dict) -> dict:
    return {
        "damage_dice": raw["damage_dice"],
        "damage_type": (raw.get("damage_type") or {}).get("name"),
        "properties": [p["property"]["name"] for p in raw.get("properties") or []],
        "range": raw["range"],
        "long_range": raw["long_range"],
        "distance_unit": raw["distance_unit"],
        "is_simple": raw["is_simple"],
        "is_improvised": raw["is_improvised"],
    }


def _usage_label(limits: dict) -> str:
    kind, param = limits["type"], limits["param"]
    if kind == "PER_DAY":
        return f"{param}/Day"
    if kind == "RECHARGE_ON_ROLL":
        return f"Recharge {param}" if param >= RULES.recharge_d6_max else f"Recharge {param}-{RULES.recharge_d6_max}"
    return f"{kind.replace('_', ' ').title()} {param}"


def _action_item(raw: dict) -> dict:
    item: dict = {"name": raw["name"], "desc": raw["desc"]}
    if raw.get("usage_limits") is not None:
        item["usage"] = _usage_label(raw["usage_limits"])
    if raw["action_type"] == "LEGENDARY_ACTION" and raw.get("legendary_action_cost") is not None:
        item["cost"] = raw["legendary_action_cost"]
    return item


def _action_lists(actions: list[dict]) -> dict[str, list[dict]]:
    lists: dict[str, list[dict]] = {field: [] for field in _ACTION_LISTS.values()}
    ordered = sorted(
        actions,
        key=lambda a: (a["order_in_statblock"] is None, a["order_in_statblock"] or 0),
    )
    for action in ordered:
        field = _ACTION_LISTS.get(action["action_type"])
        if field is None:
            raise ValueError(f"unknown action_type {action['action_type']!r} on {action['name']!r}")
        lists[field].append(_action_item(action))
    return lists


def _non_null(values: dict) -> dict:
    return {k: v for k, v in values.items() if v is not None}


def _positive_ints(values: dict, keys: tuple[str, ...]) -> dict:
    return {k: values[k] for k in keys if type(values.get(k)) is int and values[k] > 0}


def _creature_fields(raw: dict) -> dict:
    resist = raw["resistances_and_immunities"]
    return {
        "size": raw["size"]["name"],
        "type": raw["type"]["name"],
        "alignment": raw["alignment"] or "",
        "armor_class": raw["armor_class"],
        "armor_detail": raw["armor_detail"] or "",
        "hit_points": raw["hit_points"],
        "hit_dice": raw["hit_dice"] or "",
        "speed": _positive_ints(raw["speed"], _SPEED_FIELDS),
        "ability_scores": dict(raw["ability_scores"]),
        "saving_throws": _non_null(raw["saving_throws"]),
        "skill_bonuses": _non_null(raw["skill_bonuses"]),
        "damage_vulnerabilities": resist["damage_vulnerabilities_display"] or "",
        "damage_resistances": resist["damage_resistances_display"] or "",
        "damage_immunities": resist["damage_immunities_display"] or "",
        "condition_immunities": resist["condition_immunities_display"] or "",
        "passive_perception": raw["passive_perception"],
        "senses": _non_null({s: raw[f"{s}_range"] for s in _SENSE_FIELDS}),
        "languages": raw["languages"]["as_string"] or "",
        "cr": float(raw["challenge_rating"]),
        "experience_points": raw["experience_points"],
        "traits": [{"name": t["name"], "desc": t["desc"]} for t in raw["traits"]],
        **_action_lists(raw["actions"]),
    }


_DATASET_FIELDS: dict[str, Callable[[dict], dict]] = {
    "creatures": _creature_fields,
    "weapons": _weapon_fields,
}


def _flatten(raw: dict, dataset: str) -> dict:
    doc = raw["document"]
    key = doc["key"]
    slug = _slug(raw["name"])
    if not slug:
        raise ValueError(f"name {raw['name']!r} yields an empty id")
    flat = {
        "id": None,
        "slug": slug,
        "name": raw["name"],
        "edition": config.EDITION_BY_DOCUMENT.get(key),
        "source": doc["display_name"],
        "publisher": doc["publisher"]["name"],
        "third_party": key not in config.EDITION_BY_DOCUMENT,
        "source_key": raw["key"],
        "document_key": key,
    }
    if dataset == "rules":
        if not isinstance(raw["desc"], str):
            raise ValueError(f"desc of {raw['key']!r} is not a string")
        flat["description"] = raw["desc"]
        flat["id_fallbacks"] = [_slug(raw["key"])]
    elif "description" in config.PROJECTION[dataset]:
        flat["description"] = _description(raw, key)
    if dataset in _DATASET_FIELDS:
        flat.update(_DATASET_FIELDS[dataset](raw))
    return flat


def filter_allowlisted(entries: list[dict], allowed: list[str]) -> tuple[list[dict], int]:
    kept = [e for e in entries if e["document"]["key"] in allowed]
    return kept, len(entries) - len(kept)


def resolve_documents(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    resolved: list[dict] = []
    for entry in entries:
        doc = entry["document"]
        if isinstance(doc, str):
            if doc not in documents:
                raise ValueError(f"unknown document {doc!r} for entry {entry['key']!r}")
            entry = {**entry, "document": documents[doc]}
        resolved.append(entry)
    return resolved


def _id_candidates(record: dict) -> list[str]:
    slug = record["slug"]
    key = record["document_key"]
    if key == config.SRD_2024:
        candidates = [slug]
    elif key == config.SRD_2014:
        candidates = [slug, f"{slug}-5e"]
    else:
        candidates = [slug, f"{slug}-{_slug(key)}"]
    return candidates + record.get("id_fallbacks", [])


def _rank(record: dict) -> int:
    key = record["document_key"]
    if key == config.SRD_2024:
        return 0
    if key == config.SRD_2014:
        return 1
    return 2


def _assign_ids(records: list[dict], reserved: dict[str, str], overlay_ids: set[str]) -> None:
    for record in records:
        if record["source_key"] in reserved:
            record["id"] = reserved[record["source_key"]]
    claimed = {r["id"] for r in records if r["id"] is not None}
    pending = sorted((r for r in records if r["id"] is None), key=_rank)

    for record in pending:
        if record["slug"] in overlay_ids and record["slug"] not in claimed:
            record["id"] = record["slug"]
            claimed.add(record["slug"])

    for record in pending:
        if record["id"] is not None:
            continue
        free = [candidate for candidate in _id_candidates(record) if candidate not in claimed]
        if not free:
            raise ValueError(f"no free id for {record['source_key']!r}")
        record["id"] = free[0]
        claimed.add(free[0])


def build_records(
    dataset: str,
    entries: list[dict],
    reserved: dict[str, str] | None = None,
    overlays: list[dict] | None = None,
    allowlist: list[str] | None = None,
) -> list[dict]:
    allowed = config.DOCUMENT_ALLOWLIST[dataset] if allowlist is None else allowlist
    kept, dropped = filter_allowlisted(entries, allowed)
    if dropped:
        log.info("ingest.allowlist_dropped", extra={"dataset": dataset, "dropped": dropped})

    flat = [_flatten(entry, dataset) for entry in kept]
    overlay_by_id: dict[str, dict] = {}
    for overlay in overlays or []:
        if overlay["id"] in overlay_by_id:
            raise ValueError(f"duplicate overlay id {overlay['id']!r}")
        overlay_by_id[overlay["id"]] = overlay

    _assign_ids(flat, reserved or {}, set(overlay_by_id))
    records: list[dict] = []
    matched: set[str] = set()
    for rec in flat:
        projected = {key: rec[key] for key in config.PROJECTION[dataset]}
        if rec["id"] in overlay_by_id:
            projected.update(overlay_by_id[rec["id"]])
            matched.add(rec["id"])
        records.append(projected)
    records.extend(overlay for oid, overlay in overlay_by_id.items() if oid not in matched)

    seen: set[str] = set()
    for record in records:
        if not _ID_PATTERN.match(record["id"]):
            raise ValueError(f"invalid id {record['id']!r}")
        if record["id"] in seen:
            raise ValueError(f"duplicate id {record['id']!r}")
        seen.add(record["id"])
    return records


def render(records: list[dict]) -> str:
    return json.dumps(records, indent=2, ensure_ascii=False) + "\n"


def check_budget(records: list[dict]) -> str:
    if len(records) > config.MAX_ENTRIES:
        raise ValueError(f"{len(records)} entries exceed the {config.MAX_ENTRIES} budget")
    text = render(records)
    size = len(text.encode("utf-8"))
    if size > config.MAX_BYTES:
        raise ValueError(f"{size} bytes exceed the {config.MAX_BYTES} budget")
    return text


def measure_projection(dataset: str, entries: list[dict]) -> dict:
    """Size a projection for each SRD allowlist without writing anything."""

    def measure_for(allowlist: list[str]) -> dict:
        records = build_records(dataset, entries, allowlist=allowlist)
        return {"entries": len(records), "bytes": len(render(records).encode("utf-8"))}

    both = measure_for(config.DEFAULT_DOCUMENTS)
    fits = both["bytes"] <= config.MAX_BYTES
    return {
        "both": both,
        config.SRD_2014: measure_for([config.SRD_2014]),
        config.SRD_2024: measure_for([config.SRD_2024]),
        "fits_both": fits,
        "allowlist": list(config.DEFAULT_DOCUMENTS) if fits else [config.SRD_2024],
    }
