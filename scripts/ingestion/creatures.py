"""Creature-specific Open5e projection, measurement and ingestion."""


from app.constants import RULES
from app.services.logger import get_logger
from scripts.ingestion import config, core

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
        return (
            f"Recharge {param}"
            if param >= RULES.recharge_d6_max
            else f"Recharge {param}-{RULES.recharge_d6_max}"
        )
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

