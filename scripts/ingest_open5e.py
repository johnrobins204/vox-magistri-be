"""Ingest open5e snapshots into app/reference/<dataset>.json (SPEC-0012 WP-2; ADR-0007).

Reads dnd_data/<dataset>.json written by sync_open5e.py. Keeps allowlisted documents only,
projects the fields a consumer uses, assigns app-owned slug ids and applies the curated overlay.
Nothing under app/ imports this module, and it never touches the network.
Run from the repo root: python -m scripts.ingest_open5e [dataset ...]
"""

import json
import re
import shutil
import sys
from collections.abc import Callable
from pathlib import Path

from app.services.logger import get_logger

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_DIR = ROOT / "dnd_data"
REFERENCE_DIR = ROOT / "app" / "reference"
OVERLAY_DIR = ROOT / "scripts" / "overlays"
OGL_LICENSE_SOURCE = ROOT / "scripts" / "licenses" / "OGL-1.0a.txt"
DOCUMENTS_FILE = "_documents.json"
ATTRIBUTION_FILE = "ATTRIBUTION.md"
OGL_COPY_FILE = "LICENSE-OGL.txt"

MAX_BYTES = 2_000_000
MAX_ENTRIES = 2_000

SRD_2014 = "srd-2014"
SRD_2024 = "srd-2024"
EDITION_BY_DOCUMENT = {SRD_2014: "5e", SRD_2024: "5.5e"}
DEFAULT_DOCUMENTS = [SRD_2014, SRD_2024]

DOCUMENT_ALLOWLIST: dict[str, list[str]] = {
    "conditions": DEFAULT_DOCUMENTS,
    "creatures": DEFAULT_DOCUMENTS,
    "rules": DEFAULT_DOCUMENTS,
    "weapons": DEFAULT_DOCUMENTS,
    "classes": [SRD_2024],
}
PROJECTION: dict[str, tuple[str, ...]] = {
    "conditions": (
        "id",
        "name",
        "edition",
        "source",
        "publisher",
        "third_party",
        "source_key",
        "description",
    ),
    "rules": (
        "id",
        "name",
        "edition",
        "source",
        "publisher",
        "third_party",
        "source_key",
        "description",
    ),
    "weapons": (
        "id",
        "name",
        "edition",
        "source",
        "publisher",
        "third_party",
        "source_key",
        "damage_dice",
        "damage_type",
        "properties",
        "range",
        "long_range",
        "distance_unit",
        "is_simple",
        "is_improvised",
    ),
    "creatures": (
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
    ),
}
CONSUMERS: dict[str, str] = {
    "creatures": "/monster tool (REQ-0031)",
    "rules": "/rules tool (REQ-0024)",
    "weapons": "GET /api/v1/reference/weapons",
    "classes": "read-only class and subclass selection (REQ-0088)",
}

_NON_SLUG = re.compile(r"[^a-z0-9]+")
_ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
_SECTION_MARKER = re.compile(r"^<!-- document: (\S+) -->$", re.MULTILINE)
_OGL_PATTERN = re.compile(
    r"OGL[\s-]*1\.0a|Open Game License,?\s*(?:Version\s+)?1\.0a", re.IGNORECASE
)

# Audited source key -> (verified name, parent source key, hit die, feature name, level).
# Subclass hit dice in the upstream snapshot are not projected.
AUDITED_CLASS_FACTS: dict[str, tuple[str, str | None, str | None, str, int]] = {
    "srd-2024_barbarian": ("Barbarian", None, "D12", "Rage", 1),
    "srd-2024_bard": ("Bard", None, "D8", "Bardic Inspiration", 1),
    "srd-2024_cleric": ("Cleric", None, "D8", "Divine Order", 1),
    "srd-2024_druid": ("Druid", None, "D8", "Druidic", 1),
    "srd-2024_fighter": ("Fighter", None, "D10", "Fighting Style", 1),
    "srd-2024_monk": ("Monk", None, "D8", "Martial Arts", 1),
    "srd-2024_paladin": ("Paladin", None, "D10", "Lay on Hands", 1),
    "srd-2024_ranger": ("Ranger", None, "D10", "Favored Enemy", 1),
    "srd-2024_rogue": ("Rogue", None, "D8", "Sneak Attack", 1),
    "srd-2024_sorcerer": ("Sorcerer", None, "D6", "Innate Sorcery", 1),
    "srd-2024_warlock": ("Warlock", None, "D8", "Pact Magic", 1),
    "srd-2024_wizard": ("Wizard", None, "D6", "Arcane Recovery", 1),
    "srd-2024_path-of-the-berserker": (
        "Path of the Berserker",
        "srd-2024_barbarian",
        None,
        "Frenzy",
        3,
    ),
    "srd-2024_college-of-lore": (
        "College of Lore",
        "srd-2024_bard",
        None,
        "Bonus Proficiencies",
        3,
    ),
    "srd-2024_life-domain": (
        "Life Domain",
        "srd-2024_cleric",
        None,
        "Disciple of Life",
        3,
    ),
    "srd-2024_circle-of-the-land": (
        "Circle of the Land",
        "srd-2024_druid",
        None,
        "Circle of the Land Spells",
        3,
    ),
    "srd-2024_champion": (
        "Champion",
        "srd-2024_fighter",
        None,
        "Improved Critical",
        3,
    ),
    "srd-2024_warrior-of-the-open-hand": (
        "Warrior of the Open Hand",
        "srd-2024_monk",
        None,
        "Open Hand Technique",
        3,
    ),
    "srd-2024_oath-of-devotion": (
        "Oath of Devotion",
        "srd-2024_paladin",
        None,
        "Oath of Devotion Spells",
        3,
    ),
    "srd-2024_hunter": (
        "Hunter",
        "srd-2024_ranger",
        None,
        "Hunter's Lore",
        3,
    ),
    "srd-2024_thief": (
        "Thief",
        "srd-2024_rogue",
        None,
        "Fast Hands",
        3,
    ),
    "srd-2024_draconic-sorcery": (
        "Draconic Sorcery",
        "srd-2024_sorcerer",
        None,
        "Draconic Resilience",
        3,
    ),
    "srd-2024_fiend-patron": (
        "Fiend Patron",
        "srd-2024_warlock",
        None,
        "Fiend Spells",
        3,
    ),
    "srd-2024_evoker": (
        "Evoker",
        "srd-2024_wizard",
        None,
        "Evocation Savant",
        3,
    ),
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


_SPEED_FIELDS = ("walk", "burrow", "climb", "fly", "swim")
_SENSE_FIELDS = ("blindsight", "darkvision", "tremorsense", "truesight")
_ACTION_LISTS = {
    "ACTION": "actions",
    "BONUS_ACTION": "bonus_actions",
    "REACTION": "reactions",
    "LEGENDARY_ACTION": "legendary_actions",
}


def _usage_label(limits: dict) -> str:
    kind, param = limits["type"], limits["param"]
    if kind == "PER_DAY":
        return f"{param}/Day"
    if kind == "RECHARGE_ON_ROLL":
        return f"Recharge {param}" if param >= 6 else f"Recharge {param}-6"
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
    # order_in_statblock is null on some upstream actions; those sort after the ordered ones.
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
    """Every source field, including internal ones that projection drops."""
    doc = raw["document"]
    key = doc["key"]
    slug = _slug(raw["name"])
    if not slug:
        raise ValueError(f"name {raw['name']!r} yields an empty id")
    flat = {
        "id": None,
        "slug": slug,
        "name": raw["name"],
        "edition": EDITION_BY_DOCUMENT.get(key),
        "source": doc["display_name"],
        "publisher": doc["publisher"]["name"],
        "third_party": key not in EDITION_BY_DOCUMENT,
        "source_key": raw["key"],
        "document_key": key,
    }
    if dataset == "rules":
        if not isinstance(raw["desc"], str):
            raise ValueError(f"desc of {raw['key']!r} is not a string")
        flat["description"] = raw["desc"]
        flat["id_fallbacks"] = [_slug(raw["key"])]
    elif "description" in PROJECTION[dataset]:
        flat["description"] = _description(raw, key)
    if dataset in _DATASET_FIELDS:
        flat.update(_DATASET_FIELDS[dataset](raw))
    return flat


def filter_allowlisted(entries: list[dict], allowed: list[str]) -> tuple[list[dict], int]:
    kept = [e for e in entries if e["document"]["key"] in allowed]
    return kept, len(entries) - len(kept)


def resolve_documents(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    """Replace a string `document` key with its _documents.json record; inputs are not mutated."""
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
    """Bare slug first, then the suffix for the record's edition or third-party document."""
    slug = record["slug"]
    key = record["document_key"]
    if key == SRD_2024:
        candidates = [slug]
    elif key == SRD_2014:
        candidates = [slug, f"{slug}-5e"]
    else:
        candidates = [slug, f"{slug}-{_slug(key)}"]
    return candidates + record.get("id_fallbacks", [])


def _rank(record: dict) -> int:
    """Claim precedence among bulk records: 5.5e, then 5e, then third-party."""
    key = record["document_key"]
    if key == SRD_2024:
        return 0
    if key == SRD_2014:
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
        free = [c for c in _id_candidates(record) if c not in claimed]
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
    allowed = DOCUMENT_ALLOWLIST[dataset] if allowlist is None else allowlist
    kept, dropped = filter_allowlisted(entries, allowed)
    if dropped:
        log.info("ingest.allowlist_dropped", extra={"dataset": dataset, "dropped": dropped})

    flat = [_flatten(e, dataset) for e in kept]
    overlay_by_id: dict[str, dict] = {}
    for overlay in overlays or []:
        if overlay["id"] in overlay_by_id:
            raise ValueError(f"duplicate overlay id {overlay['id']!r}")
        overlay_by_id[overlay["id"]] = overlay

    _assign_ids(flat, reserved or {}, set(overlay_by_id))

    records: list[dict] = []
    matched: set[str] = set()
    for rec in flat:
        projected = {key: rec[key] for key in PROJECTION[dataset]}
        if rec["id"] in overlay_by_id:
            projected.update(overlay_by_id[rec["id"]])
            matched.add(rec["id"])
        records.append(projected)
    records.extend(o for oid, o in overlay_by_id.items() if oid not in matched)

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
    if len(records) > MAX_ENTRIES:
        raise ValueError(f"{len(records)} entries exceed the {MAX_ENTRIES} budget")
    text = render(records)
    size = len(text.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"{size} bytes exceed the {MAX_BYTES} budget")
    return text


# Output field -> path in an open5e creature entry. Paths missing from the snapshot are reported.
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
    """Size the slim projection without writing it; reports instead of enforcing the budget."""
    entries = json.loads((Path(snapshot_dir) / f"{dataset}.json").read_text(encoding="utf-8"))
    kept, dropped = filter_allowlisted(entries, allowlist)
    flat = [
        {
            "id": None,
            "slug": _slug(raw["name"]),
            "document_key": raw["document"]["key"],
            "source_key": raw["key"],
        }
        for raw in kept
    ]
    _assign_ids(flat, {}, set())

    records: list[dict] = []
    for raw, rec in zip(kept, flat, strict=True):
        doc = raw["document"]
        projected: dict = {
            "id": rec["id"],
            "edition": EDITION_BY_DOCUMENT.get(doc["key"]),
            "source": doc["display_name"],
            "publisher": doc["publisher"]["name"],
            "third_party": doc["key"] not in EDITION_BY_DOCUMENT,
            "source_key": raw["key"],
        }
        for field, path in CANDIDATE_CREATURE_FIELDS.items():
            value = _creature_value(raw, path)
            if value is not _MISSING:
                projected[field] = value
        records.append(projected)

    present = [f for f in CANDIDATE_CREATURE_FIELDS if any(f in r for r in records)]
    absent = [f for f in CANDIDATE_CREATURE_FIELDS if f not in present]
    field_bytes = {
        f: sum(len(json.dumps(r[f], ensure_ascii=False).encode("utf-8")) for r in records if f in r)
        for f in present
    }
    size = len(render(records).encode("utf-8"))
    return {
        "dataset": dataset,
        "allowlist": list(allowlist),
        "entries": len(records),
        "dropped": dropped,
        "bytes": size,
        "within_budget": len(records) <= MAX_ENTRIES and size <= MAX_BYTES,
        "fields_present": present,
        "fields_absent": absent,
        "field_bytes": field_bytes,
        "licenses": {key: _license_text(key, documents) for key in allowlist},
    }


def measure_projection(dataset: str, entries: list[dict]) -> dict:
    """Size a dataset's projection for each SRD allowlist without writing anything (SPEC-0018).

    Both SRDs are used when their projection fits MAX_BYTES, otherwise 2024 only.
    """

    def measure_for(allowlist: list[str]) -> dict:
        records = build_records(dataset, entries, allowlist=allowlist)
        return {"entries": len(records), "bytes": len(render(records).encode("utf-8"))}

    both = measure_for(DEFAULT_DOCUMENTS)
    fits = both["bytes"] <= MAX_BYTES
    return {
        "both": both,
        SRD_2014: measure_for([SRD_2014]),
        SRD_2024: measure_for([SRD_2024]),
        "fits_both": fits,
        "allowlist": list(DEFAULT_DOCUMENTS) if fits else [SRD_2024],
    }


def _load_reserved(out_path: Path) -> dict[str, str]:
    """source_key -> id from the previously committed file, so those ids never move."""
    if not out_path.exists():
        return {}
    previous = json.loads(out_path.read_text(encoding="utf-8"))
    return {r["source_key"]: r["id"] for r in previous if "source_key" in r}


def _load_overlays(dataset: str, overlay_path: Path | None) -> list[dict]:
    if overlay_path is None:
        path = OVERLAY_DIR / f"{dataset}.json"
        if not path.exists():
            return []
    else:
        path = overlay_path
    return json.loads(path.read_text(encoding="utf-8"))


def _load_documents(snapshot_dir: Path) -> dict[str, dict] | None:
    path = Path(snapshot_dir) / DOCUMENTS_FILE
    if not path.exists():
        return None
    return {doc["key"]: doc for doc in json.loads(path.read_text(encoding="utf-8"))}


def _license_text(key: str, documents: dict[str, dict]) -> str:
    licenses = (documents.get(key) or {}).get("licenses") or []
    names = [lic["name"] for lic in licenses if lic.get("name")]
    if not names:
        raise ValueError(f"allowlisted document {key!r} has no licenses in {DOCUMENTS_FILE}")
    return "; ".join(names)


def _ogl_documents(keys: list[str], documents: dict[str, dict]) -> list[str]:
    """Every allowlisted document needs a license; returns the keys licensed under OGL 1.0a."""
    return [key for key in keys if _OGL_PATTERN.search(_license_text(key, documents))]


def _read_sections(path: Path) -> dict[str, str]:
    """document key -> section body, from a previously written attribution file."""
    if not path.exists():
        return {}
    parts = _SECTION_MARKER.split(path.read_text(encoding="utf-8"))
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}


def _render_section(
    key: str, doc: dict, documents: dict[str, dict], *, classes_present: bool = False
) -> str:
    if key == SRD_2024 and classes_present:
        return "\n".join(
            [
                f"## {doc['display_name']}",
                "",
                "This work includes material from the System Reference Document 5.2.1 "
                '("SRD 5.2.1") by Wizards of the Coast LLC, available at '
                "https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the "
                "Creative Commons Attribution 4.0 International License, available at "
                "https://creativecommons.org/licenses/by/4.0/legalcode.",
                "",
                "Modifications: only audited names, parent links, hit-die notation, and "
                "representative feature names and levels were projected from the source "
                "fields. The records use repo-owned slugs; no descriptive prose is copied, "
                "and non-2024 records are excluded.",
            ]
        )
    return "\n".join(
        [
            f"## {doc['display_name']}",
            "",
            f"- Publisher: {doc['publisher']['name']}",
            f"- License: {_license_text(key, documents)}",
            f"- Permalink: {doc['permalink']}",
            f"- Third-party: {'no' if key in EDITION_BY_DOCUMENT else 'yes'}",
        ]
    )


def write_attribution(documents: dict[str, dict], used_keys: list[str], out_path: Path) -> str:
    """Render sections for used_keys; keep sections of other documents as previously written."""
    out_path = Path(out_path)
    sections = _read_sections(out_path)
    classes_present = (out_path.parent / "classes.json").exists()
    for key in set(used_keys):
        sections[key] = _render_section(
            key, documents[key], documents, classes_present=classes_present
        )
    body = "\n\n".join(f"<!-- document: {key} -->\n{sections[key]}" for key in sorted(sections))
    text = (
        f"# Attribution\n\nGenerated by scripts/ingest_open5e.py. Do not edit by hand.\n\n{body}\n"
    )
    out_path.write_text(text, encoding="utf-8", newline="\n")
    return text


def ingest(
    dataset: str,
    snapshot_dir: Path,
    out_path: Path,
    overlay_path: Path | None = None,
) -> int:
    if dataset == "classes":
        return ingest_classes(snapshot_dir, out_path)
    if dataset not in CONSUMERS:
        raise ValueError(f"{dataset!r} has no consumer in CONSUMERS; not ingesting")
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = json.loads((snapshot_dir / f"{dataset}.json").read_text(encoding="utf-8"))
    allowed = DOCUMENT_ALLOWLIST[dataset]
    documents = _load_documents(snapshot_dir)
    if dataset == "rules":
        if documents is None:
            raise ValueError(
                f"{DOCUMENTS_FILE} is missing in {snapshot_dir}; run python -m scripts.sync_open5e"
            )
        entries = resolve_documents(entries, documents)
    records = build_records(
        dataset,
        entries,
        reserved=_load_reserved(out_path),
        overlays=_load_overlays(dataset, overlay_path),
    )
    text = check_budget(records)

    ogl_keys: list[str] = []
    if documents is None:
        log.warning("ingest.documents_missing", extra={"dataset": dataset, "file": DOCUMENTS_FILE})
    else:
        ogl_keys = _ogl_documents(allowed, documents)
        if ogl_keys and not OGL_LICENSE_SOURCE.exists():
            raise FileNotFoundError(
                f"{', '.join(ogl_keys)} allowlisted under OGL 1.0a but {OGL_LICENSE_SOURCE} is missing"
            )

    out_path.write_text(text, encoding="utf-8", newline="\n")
    if documents is not None:
        kept, _ = filter_allowlisted(entries, allowed)
        used = [e["document"]["key"] for e in kept]
        write_attribution(documents, used, out_path.parent / ATTRIBUTION_FILE)
        if ogl_keys:
            shutil.copyfile(OGL_LICENSE_SOURCE, out_path.parent / OGL_COPY_FILE)
    return len(records)


def _class_document_key(record: dict) -> str | None:
    document = record.get("document")
    if isinstance(document, str):
        return document
    if isinstance(document, dict):
        key = document.get("key")
        return key if isinstance(key, str) else None
    return None


def _validate_class_document(documents: dict[str, dict]) -> dict:
    document = documents.get(SRD_2024)
    if document is None:
        raise ValueError(f"{DOCUMENTS_FILE} has no {SRD_2024!r} document")
    publisher = document.get("publisher")
    if not isinstance(publisher, dict) or publisher.get("name") != "Wizards of the Coast":
        raise ValueError(f"{SRD_2024!r} publisher is not the audited publisher")
    document_licenses = document.get("licenses")
    if not isinstance(document_licenses, list):
        raise ValueError(f"{SRD_2024!r} has no valid license metadata")
    licenses = [
        item["name"].casefold()
        for item in document_licenses
        if isinstance(item, dict) and isinstance(item.get("name"), str)
    ]
    if not any(
        "creative commons attribution 4.0" in name or "cc by 4.0" in name for name in licenses
    ):
        raise ValueError(f"{SRD_2024!r} is missing the audited CC BY 4.0 license")
    return document


def build_class_catalog(entries: list[dict], documents: dict[str, dict]) -> list[dict]:
    """Validate the audited 2024 class census and project its approved fact subset."""
    document = _validate_class_document(documents)
    by_key: dict[str, dict] = {}
    seen_slugs: dict[str, str] = {}

    for record in entries:
        if not isinstance(record, dict):
            raise ValueError(f"invalid class record {record!r}: expected an object")
        source_key = record.get("key")
        if not isinstance(source_key, str) or not source_key:
            raise ValueError("class record has a missing or invalid source key")
        document_key = _class_document_key(record)
        if source_key in AUDITED_CLASS_FACTS and document_key != SRD_2024:
            raise ValueError(f"{source_key!r} has document {document_key!r}; expected {SRD_2024!r}")
        if document_key != SRD_2024:
            continue
        if source_key in by_key:
            raise ValueError(f"duplicate source key {source_key!r}")
        by_key[source_key] = record

        name = record.get("name")
        if isinstance(name, str):
            slug = _slug(name)
            if slug in seen_slugs:
                raise ValueError(
                    f"duplicate id {slug!r} from {seen_slugs[slug]!r} and {source_key!r}"
                )
            seen_slugs[slug] = source_key

    unexpected = sorted(set(by_key) - set(AUDITED_CLASS_FACTS))
    missing = sorted(set(AUDITED_CLASS_FACTS) - set(by_key))
    if unexpected or missing:
        details = []
        if unexpected:
            details.append(f"unexpected srd-2024 source keys: {', '.join(unexpected)}")
        if missing:
            details.append(f"missing audited source keys: {', '.join(missing)}")
        raise ValueError("; ".join(details))

    id_by_source_key = {
        source_key: _slug(name) for source_key, (name, _, _, _, _) in AUDITED_CLASS_FACTS.items()
    }
    catalog: list[dict] = []
    for source_key, (
        expected_name,
        parent_key,
        hit_die,
        feature_name,
        level,
    ) in AUDITED_CLASS_FACTS.items():
        record = by_key[source_key]
        if record.get("name") != expected_name:
            raise ValueError(
                f"{source_key!r} name {record.get('name')!r} does not match audited "
                f"name {expected_name!r}"
            )
        class_id = _slug(expected_name)
        if not _ID_PATTERN.fullmatch(class_id):
            raise ValueError(f"{source_key!r} yields invalid repo id {class_id!r}")

        subclass = record.get("subclass_of")
        actual_parent_key = subclass.get("key") if isinstance(subclass, dict) else None
        if actual_parent_key != parent_key:
            raise ValueError(
                f"{source_key!r} parent {actual_parent_key!r} does not match audited "
                f"parent {parent_key!r}"
            )
        if parent_key is not None and parent_key not in id_by_source_key:
            raise ValueError(f"{source_key!r} references missing parent {parent_key!r}")

        facts: list[dict] = []
        if hit_die is not None:
            actual_die = record.get("hit_dice")
            if actual_die != hit_die:
                raise ValueError(
                    f"{source_key!r} hit_dice {actual_die!r} does not match audited "
                    f"hit die {hit_die!r}"
                )
            facts.append({"kind": "hit_die", "value": hit_die, "level": None})

        features = record.get("features")
        if not isinstance(features, list):
            raise ValueError(f"{source_key!r} has no valid features array")
        named_features = [
            feature
            for feature in features
            if isinstance(feature, dict)
            and isinstance(feature.get("name"), str)
            and feature["name"].casefold() == feature_name.casefold()
        ]
        if any(not isinstance(feature.get("gained_at"), list) for feature in named_features):
            raise ValueError(
                f"{source_key!r} feature {feature_name!r} has invalid gained_at levels"
            )
        found_level = any(
            isinstance(gained, dict)
            and type(gained.get("level")) is int
            and 1 <= gained["level"] <= 20
            and gained["level"] == level
            for feature in named_features
            for gained in feature.get("gained_at", [])
        )
        if not found_level:
            raise ValueError(
                f"{source_key!r} is missing audited feature {feature_name!r} at level "
                f"{level} (1-20)"
            )
        facts.append({"kind": "feature", "value": feature_name, "level": level})
        if not facts:
            raise ValueError(f"{source_key!r} has no audited facts")

        catalog.append(
            {
                "id": class_id,
                "name": expected_name,
                "edition": "5.5e",
                "source": "System Reference Document 5.2.1",
                "publisher": document["publisher"]["name"],
                "third_party": False,
                "source_key": source_key,
                "parent_id": id_by_source_key[parent_key] if parent_key else None,
                "facts": facts,
            }
        )

    ids = [record["id"] for record in catalog]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate repo-owned class ids in audited census")
    return sorted(catalog, key=lambda record: record["id"])


def ingest_classes(snapshot_dir: Path, out_path: Path) -> int:
    """Generate the audited 2024-only class catalog and its attribution offline."""
    snapshot_dir = Path(snapshot_dir)
    out_path = Path(out_path)
    entries = json.loads((snapshot_dir / "classes.json").read_text(encoding="utf-8"))
    documents = _load_documents(snapshot_dir)
    if documents is None:
        raise ValueError(f"{DOCUMENTS_FILE} is missing in {snapshot_dir}")
    records = build_class_catalog(entries, documents)
    text = check_budget(records)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8", newline="\n")
    write_attribution(documents, [SRD_2024], out_path.parent / ATTRIBUTION_FILE)
    return len(records)


def main() -> None:
    if sys.argv[1:2] == ["--measure"]:
        if len(sys.argv) != 3:
            raise SystemExit("usage: python -m scripts.ingest_open5e --measure <dataset>")
        dataset = sys.argv[2]
        entries = json.loads((SNAPSHOT_DIR / f"{dataset}.json").read_text(encoding="utf-8"))
        print(json.dumps(measure_projection(dataset, entries), indent=2))
        return
    if not (SNAPSHOT_DIR / DOCUMENTS_FILE).exists():
        raise SystemExit(f"missing dnd_data/{DOCUMENTS_FILE}; run python -m scripts.sync_open5e")
    datasets = sys.argv[1:] or sorted(CONSUMERS)
    for dataset in datasets:
        count = ingest(dataset, SNAPSHOT_DIR, REFERENCE_DIR / f"{dataset}.json")
        print(f"wrote {count} {dataset} entries to app/reference/{dataset}.json")


if __name__ == "__main__":
    main()
