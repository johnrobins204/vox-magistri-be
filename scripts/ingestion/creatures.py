"""Creature-specific Open5e projection, measurement and ingestion."""

import json
from pathlib import Path

from app.constants import RULES
from app.services.logger import get_logger
from scripts.ingestion import attribution, config, core, io

PROJECTION = (
    "id",
    "name",
    "edition",
    "source",
    "publisher",
    "third_party",
    "source_key",
    "size",
    "type",
    "alignment",
    "armor_class",
    "armor_detail",
    "hit_points",
    "hit_dice",
    "speed",
    "ability_scores",
    "saving_throws",
    "skill_bonuses",
    "damage_vulnerabilities",
    "damage_resistances",
    "damage_immunities",
    "condition_immunities",
    "passive_perception",
    "senses",
    "languages",
    "cr",
    "experience_points",
    "traits",
    "actions",
    "bonus_actions",
    "reactions",
    "legendary_actions",
)

CANDIDATE_CREATURE_FIELDS: dict[str, tuple[str, ...]] = {
    "name": ("name",),
    "size": ("size",),
    "type": ("type",),
    "alignment": ("alignment",),
    "armor_class": ("armor_class",),
    "hit_points": ("hit_points",),
    "hit_dice": ("hit_dice",),
    "speed": ("speed",),
    "ability_scores": ("ability_scores",),
    "saving_throws": ("saving_throws",),
    "skill_bonuses": ("skill_bonuses",),
    "damage_vulnerabilities": ("resistances_and_immunities", "damage_vulnerabilities"),
    "damage_resistances": ("resistances_and_immunities", "damage_resistances"),
    "damage_immunities": ("resistances_and_immunities", "damage_immunities"),
    "condition_immunities": ("resistances_and_immunities", "condition_immunities"),
    "senses": ("senses",),
    "languages": ("languages",),
    "challenge_rating_text": ("challenge_rating_text",),
    "cr": ("challenge_rating",),
    "actions": ("actions",),
    "reactions": ("reactions",),
    "legendary_actions": ("legendary_actions",),
    "traits": ("traits",),
}

_MISSING = object()
_SPEED_FIELDS = ("walk", "burrow", "climb", "fly", "swim")
_SENSE_FIELDS = ("blindsight", "darkvision", "tremorsense", "truesight")
_ACTION_LISTS = {
    "ACTION": "actions",
    "BONUS_ACTION": "bonus_actions",
    "REACTION": "reactions",
    "LEGENDARY_ACTION": "legendary_actions",
}

log = get_logger(__name__)


def _non_null(values: dict) -> dict:
    return {key: value for key, value in values.items() if value is not None}


def _positive_ints(values: dict, keys: tuple[str, ...]) -> dict:
    return {key: values[key] for key in keys if type(values.get(key)) is int and values[key] > 0}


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
        key=lambda action: (
            action["order_in_statblock"] is None,
            action["order_in_statblock"] or 0,
        ),
    )
    for action in ordered:
        field = _ACTION_LISTS.get(action["action_type"])
        if field is None:
            raise ValueError(f"unknown action_type {action['action_type']!r} on {action['name']!r}")
        lists[field].append(_action_item(action))
    return lists


def _transform(raw: dict) -> dict:
    resistances = raw["resistances_and_immunities"]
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
        "damage_vulnerabilities": resistances["damage_vulnerabilities_display"] or "",
        "damage_resistances": resistances["damage_resistances_display"] or "",
        "damage_immunities": resistances["damage_immunities_display"] or "",
        "condition_immunities": resistances["condition_immunities_display"] or "",
        "passive_perception": raw["passive_perception"],
        "senses": _non_null({sense: raw[f"{sense}_range"] for sense in _SENSE_FIELDS}),
        "languages": raw["languages"]["as_string"] or "",
        "cr": float(raw["challenge_rating"]),
        "experience_points": raw["experience_points"],
        "traits": [{"name": trait["name"], "desc": trait["desc"]} for trait in raw["traits"]],
        **_action_lists(raw["actions"]),
    }


def _flatten(raw: dict) -> dict:
    document = raw["document"]
    document_key = document["key"]
    slug = core._slug(raw["name"])
    if not slug:
        raise ValueError(f"name {raw['name']!r} yields an empty id")
    return {
        "id": None,
        "slug": slug,
        "name": raw["name"],
        "edition": config.EDITION_BY_DOCUMENT.get(document_key),
        "source": document["display_name"],
        "publisher": document["publisher"]["name"],
        "third_party": document_key not in config.EDITION_BY_DOCUMENT,
        "source_key": raw["key"],
        "document_key": document_key,
        **_transform(raw),
    }


def build_records(
    entries: list[dict],
    reserved: dict[str, str] | None = None,
    overlays: list[dict] | None = None,
    allowlist: list[str] | None = None,
) -> list[dict]:
    """Project allowlisted creature entries and assign stable repository ids."""
    allowed = config.DOCUMENT_ALLOWLIST["creatures"] if allowlist is None else allowlist
    kept, dropped = core.filter_allowlisted(entries, allowed)
    if dropped:
        log.info("ingest.allowlist_dropped", extra={"dataset": "creatures", "dropped": dropped})

    flat = [_flatten(entry) for entry in kept]
    overlay_by_id: dict[str, dict] = {}
    for overlay in overlays or []:
        if overlay["id"] in overlay_by_id:
            raise ValueError(f"duplicate overlay id {overlay['id']!r}")
        overlay_by_id[overlay["id"]] = overlay

    core._assign_ids(flat, reserved or {}, set(overlay_by_id))
    records: list[dict] = []
    matched: set[str] = set()
    for record in flat:
        projected = {key: record[key] for key in PROJECTION}
        if record["id"] in overlay_by_id:
            projected.update(overlay_by_id[record["id"]])
            matched.add(record["id"])
        records.append(projected)
    records.extend(overlay for oid, overlay in overlay_by_id.items() if oid not in matched)

    seen: set[str] = set()
    for record in records:
        if not core._ID_PATTERN.match(record["id"]):
            raise ValueError(f"invalid id {record['id']!r}")
        if record["id"] in seen:
            raise ValueError(f"duplicate id {record['id']!r}")
        seen.add(record["id"])
    return records


def measure_projection(entries: list[dict]) -> dict:
    """Size the creature projection for each SRD allowlist without writing."""

    def measure_for(allowlist: list[str]) -> dict:
        records = build_records(entries, allowlist=allowlist)
        return {"entries": len(records), "bytes": len(core.render(records).encode("utf-8"))}

    both = measure_for(config.DEFAULT_DOCUMENTS)
    return {
        "both": both,
        config.SRD_2014: measure_for([config.SRD_2014]),
        config.SRD_2024: measure_for([config.SRD_2024]),
        "fits_both": both["bytes"] <= config.MAX_BYTES,
        "allowlist": (
            list(config.DEFAULT_DOCUMENTS)
            if both["bytes"] <= config.MAX_BYTES
            else [config.SRD_2024]
        ),
    }


def _creature_value(raw: dict, path: tuple[str, ...]) -> object:
    node: object = raw
    for key in path:
        if not isinstance(node, dict) or key not in node:
            return _MISSING
        node = node[key]
    return node


def measure(
    dataset: str, snapshot_dir: Path, documents: dict[str, dict], allowlist: list[str]
) -> dict:
    """Report raw candidate field sizes and budget totals without writing."""
    entries = io.read_json(Path(snapshot_dir) / f"{dataset}.json")
    kept, dropped = core.filter_allowlisted(entries, allowlist)
    flat = [
        {
            "id": None,
            "slug": core._slug(raw["name"]),
            "document_key": raw["document"]["key"],
            "source_key": raw["key"],
        }
        for raw in kept
    ]
    core._assign_ids(flat, {}, set())

    records: list[dict] = []
    for raw, record in zip(kept, flat, strict=True):
        document = raw["document"]
        projected: dict = {
            "id": record["id"],
            "edition": config.EDITION_BY_DOCUMENT.get(document["key"]),
            "source": document["display_name"],
            "publisher": document["publisher"]["name"],
            "third_party": document["key"] not in config.EDITION_BY_DOCUMENT,
            "source_key": raw["key"],
        }
        for field, path in CANDIDATE_CREATURE_FIELDS.items():
            value = _creature_value(raw, path)
            if value is not _MISSING:
                projected[field] = value
        records.append(projected)

    present = [
        field for field in CANDIDATE_CREATURE_FIELDS if any(field in record for record in records)
    ]
    absent = [field for field in CANDIDATE_CREATURE_FIELDS if field not in present]
    field_bytes = {
        field: sum(
            len(json.dumps(record[field], ensure_ascii=False).encode("utf-8"))
            for record in records
            if field in record
        )
        for field in present
    }
    size = len(core.render(records).encode("utf-8"))
    return {
        "dataset": dataset,
        "allowlist": list(allowlist),
        "entries": len(records),
        "dropped": dropped,
        "bytes": size,
        "within_budget": len(records) <= config.MAX_ENTRIES and size <= config.MAX_BYTES,
        "fields_present": present,
        "fields_absent": absent,
        "field_bytes": field_bytes,
        "licenses": {key: attribution._license_text(key, documents) for key in allowlist},
    }


def ingest(
    snapshot_dir: Path,
    out_path: Path,
    overlay_path: Path | None = None,
) -> int:
    """Generate the allowlisted creature catalog and attribution offline."""
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = io.read_json(snapshot_dir / "creatures.json")
    allowed = config.DOCUMENT_ALLOWLIST["creatures"]
    documents = io._load_documents(snapshot_dir)
    records = build_records(
        entries,
        reserved=io._load_reserved(out_path),
        overlays=io._load_overlays("creatures", overlay_path),
    )
    text = core.check_budget(records)

    ogl_keys: list[str] = []
    if documents is None:
        log.warning(
            "ingest.documents_missing",
            extra={"dataset": "creatures", "file": config.DOCUMENTS_FILE},
        )
    else:
        ogl_keys = attribution._ogl_documents(allowed, documents)
        if ogl_keys and not io.exists(config.OGL_LICENSE_SOURCE):
            raise FileNotFoundError(
                f"{', '.join(ogl_keys)} allowlisted under OGL 1.0a but "
                f"{config.OGL_LICENSE_SOURCE} is missing"
            )

    io.write_text(out_path, text)
    if documents is not None:
        kept, _ = core.filter_allowlisted(entries, allowed)
        used = [entry["document"]["key"] for entry in kept]
        attribution.write_attribution(documents, used, out_path.parent / config.ATTRIBUTION_FILE)
        if ogl_keys:
            io.copy_file(config.OGL_LICENSE_SOURCE, out_path.parent / config.OGL_COPY_FILE)
    return len(records)
