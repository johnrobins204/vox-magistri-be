"""Pure copy-first checks, saves, spell and resource resolution."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from app.intelligence.character_mods import (
    server_ability_modifier,
    server_save_bonus,
    server_skill_bonus,
)
from app.intelligence.tools.roll import evaluate
from app.services.action_economy_transitions import ActionEconomyError


def _copy(value: Any) -> Any:
    if hasattr(value, "model_copy"):
        return value.model_copy(deep=True)
    return deepcopy(value)


def _get(value: Any, name: str, default: Any = None) -> Any:
    if isinstance(value, dict):
        return value.get(name, default)
    return getattr(value, name, default)


def _source(character: Any, npc_profile: Any) -> Any:
    return character if character is not None else npc_profile


def _ability_name(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def resolve_check(
    step: dict[str, Any] | Any,
    character: Any,
    npc_profile: Any,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    if source is None:
        raise ActionEconomyError("missing check source")
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        economy = _get(source, "economy_profile", None)
        checks = (
            _get(economy, "checks_and_saves", {})
            if economy is not None
            else _get(source, "checks_and_saves", {})
        )
        state = checks.get(ability) if isinstance(checks, dict) else None
        if isinstance(state, dict):
            modifier += int(state.get("misc_bonus", 0))
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def resolve_save(
    step: dict[str, Any] | Any,
    character: Any,
    npc_profile: Any,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    if source is None:
        raise ActionEconomyError("missing save source")
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def _spell_data(source: Any) -> tuple[Any, bool]:
    spellcasting = _get(source, "spellcasting", {})
    economy = _get(source, "economy_profile", None)
    if economy is not None:
        economy_spellcasting = _get(economy, "spellcasting", {})
        if economy_spellcasting:
            spellcasting = economy_spellcasting
    return spellcasting, isinstance(spellcasting, dict)


def _spell_known(spellcasting: Any, spell_id: str) -> tuple[bool, int | None, bool]:
    if isinstance(spellcasting, dict):
        known = spellcasting.get("known_spells", [])
        prepared = spellcasting.get("prepared_spells", [])
        spells = spellcasting.get("spells", [])
    else:
        known = _get(spellcasting, "known_spells", [])
        prepared = _get(spellcasting, "prepared_spells", [])
        spells = _get(spellcasting, "spells", [])
    if isinstance(known, list) and spell_id in known:
        known_result = True
    else:
        known_result = False
    prepared_result = isinstance(prepared, list) and spell_id in prepared
    metadata_level: int | None = None
    if isinstance(spells, list):
        for spell in spells:
            slug = (
                spell.get("spell_slug")
                if isinstance(spell, dict)
                else _get(spell, "spell_slug", None)
            )
            if slug == spell_id:
                level = (
                    spell.get("level") if isinstance(spell, dict) else _get(spell, "level", None)
                )
                metadata_level = level if isinstance(level, int) else None
                prepared_result = prepared_result or bool(
                    spell.get("prepared")
                    if isinstance(spell, dict)
                    else _get(spell, "prepared", True)
                )
                known_result = True
    return known_result or prepared_result, metadata_level, prepared_result


def resolve_spell(
    spell_id: str,
    character: Any,
    npc_profile: Any,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    if source is None:
        raise ActionEconomyError("missing spellcasting source")
    source_copy = _copy(source)
    spellcasting, _ = _spell_data(source_copy)
    eligible, metadata_level, _ = _spell_known(spellcasting, spell_id)
    if not eligible:
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = metadata_level if level is None else level
    if resolved_level is None:
        resolved_level = 1
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    if isinstance(spellcasting, dict):
        slots = spellcasting.get("slots_current")
        if isinstance(slots, dict):
            key = f"level_{resolved_level}"
            remaining = slots.get(key, 0)
            if not isinstance(remaining, int) or remaining < 1:
                raise ActionEconomyError("insufficient spell slots")
            slots[key] = remaining - 1
        else:
            raise ActionEconomyError("missing spell slots")
    else:
        slots = _get(spellcasting, "slots", {})
        if isinstance(slots, dict):
            pool = slots.get(resolved_level)
            if pool is None:
                raise ActionEconomyError("missing spell slots")
            if hasattr(pool, "expend"):
                pool.expend()
            else:
                raise ActionEconomyError("missing spell slots")
        else:
            raise ActionEconomyError("missing spell slots")
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def _normalize_trigger(trigger: str) -> str:
    return trigger.strip().lower().replace("-", "_")


def resolve_resource(
    resource_id: str,
    character: Any,
    npc_profile: Any,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    if source is None:
        raise ActionEconomyError("missing resource source")
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        spellcasting, _ = _spell_data(source_copy)
        if isinstance(spellcasting, dict):
            slots = spellcasting.get("slots_current")
            if isinstance(slots, dict):
                for level in range(1, 10):
                    key = f"level_{level}"
                    value = slots.get(key, 0)
                    if isinstance(value, int) and value > 0:
                        slots[key] = value - 1
                        return {
                            "kind": "resource",
                            "resource_id": resource_id,
                            "remaining": slots[key],
                            "success": True,
                            "character": source_copy if character is not None else None,
                            "npc_profile": source_copy if npc_profile is not None else None,
                        }
        raise ActionEconomyError("insufficient spell slots")

    economy = _get(source_copy, "economy_profile", None)
    inventory = _get(economy, "inventory_charges", None) if economy is not None else None
    if inventory is None:
        inventory = _get(source_copy, "inventory_charges", None)
    if inventory is None:
        participant_profile = npc_profile
        inventory = _get(participant_profile, "inventory_charges", None)
    if isinstance(inventory, dict) and resource_id in inventory:
        value = inventory[resource_id]
        if isinstance(value, dict):
            current = value.get("current", value.get("remaining", 0))
            if not isinstance(current, int) or current < amount:
                raise ActionEconomyError("persistent resource exhausted")
            value["current"] = current - amount
            remaining = value["current"]
        else:
            if not isinstance(value, int) or value < amount:
                raise ActionEconomyError("persistent resource exhausted")
            inventory[resource_id] = value - amount
            remaining = inventory[resource_id]
        return {
            "kind": "resource",
            "resource_id": resource_id,
            "remaining": remaining,
            "success": True,
            "character": source_copy if character is not None else None,
            "npc_profile": source_copy if npc_profile is not None else None,
        }

    features = _get(economy, "features", None) if economy is not None else None
    if features is None:
        features = _get(source_copy, "features", None)
    if features is None:
        features = _get(npc_profile, "features", None)
    if isinstance(features, dict) and resource_id in features:
        feature = features[resource_id]
        if isinstance(feature, dict):
            current = feature.get("current", feature.get("uses_remaining"))
            if not isinstance(current, int) or current < amount:
                raise ActionEconomyError("persistent resource exhausted")
            feature["current"] = current - amount
            remaining = feature["current"]
        else:
            current = _get(feature, "uses_remaining", _get(feature, "current", None))
            if not isinstance(current, int) or current < amount:
                raise ActionEconomyError("persistent resource exhausted")
            if hasattr(feature, "expend"):
                feature.expend(amount)
            else:
                feature.uses_remaining = current - amount
            remaining = _get(feature, "uses_remaining", _get(feature, "current", 0))
        return {
            "kind": "resource",
            "resource_id": resource_id,
            "remaining": remaining,
            "success": True,
            "character": source_copy if character is not None else None,
            "npc_profile": source_copy if npc_profile is not None else None,
        }

    progression = _get(source_copy, "progression", None)
    progression_features = _get(progression, "features", None)
    if isinstance(progression_features, list):
        for feature in progression_features:
            slug = feature.get("slug") if isinstance(feature, dict) else _get(feature, "slug", None)
            if slug == resource_id:
                current = (
                    feature.get("uses_remaining")
                    if isinstance(feature, dict)
                    else _get(feature, "uses_remaining", None)
                )
                if not isinstance(current, int) or current < amount:
                    raise ActionEconomyError("persistent resource exhausted")
                if isinstance(feature, dict):
                    feature["uses_remaining"] = current - amount
                elif hasattr(feature, "expend"):
                    feature.expend(amount)
                else:
                    feature.uses_remaining = current - amount
                remaining = (
                    feature.get("uses_remaining")
                    if isinstance(feature, dict)
                    else _get(feature, "uses_remaining", 0)
                )
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": remaining,
                    "success": True,
                    "character": source_copy,
                    "npc_profile": None,
                }
    raise ActionEconomyError("unregistered persistent resource")


def recharge_resources(
    character: Any,
    npc_profile: Any,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    sources: list[tuple[str, Any]] = []
    if character is not None:
        sources.append(("character", _copy(character)))
    if npc_profile is not None:
        sources.append(("npc_profile", _copy(npc_profile)))

    for _source_name, source in sources:
        economy = _get(source, "economy_profile", None)
        inventory = _get(economy, "inventory_charges", None) if economy is not None else None
        if inventory is None:
            inventory = _get(source, "inventory_charges", None)
        if isinstance(inventory, dict):
            for _resource_id, value in inventory.items():
                if not isinstance(value, dict):
                    continue
                recharge_on = _normalize_trigger(str(value.get("recharge_on", "none")))
                matches = recharge_on == trigger or (
                    trigger == "long_rest" and recharge_on in ("short_rest", "long_rest")
                )
                if matches:
                    current = value.get("current", value.get("remaining", 0))
                    maximum = value.get("maximum", value.get("max", current))
                    if isinstance(current, int) and isinstance(maximum, int):
                        value["current"] = maximum
                        value["remaining"] = value["current"]

        features = _get(economy, "features", None) if economy is not None else None
        if features is None:
            features = _get(source, "features", None)
        if isinstance(features, dict):
            for feature in features.values():
                if not isinstance(feature, dict):
                    continue
                recharge_on = _normalize_trigger(str(feature.get("recharge_on", "none")))
                matches = recharge_on == trigger or (
                    trigger == "long_rest" and recharge_on in ("short_rest", "long_rest")
                )
                if matches:
                    current_key = "current" if "current" in feature else "uses_remaining"
                    maximum_key = "maximum" if "maximum" in feature else "max_uses"
                    maximum = feature.get(maximum_key)
                    if isinstance(maximum, int):
                        current = feature.get(current_key, 0)
                        if isinstance(current, int):
                            feature[current_key] = maximum

        progression = _get(source, "progression", None)
        progression_features = _get(progression, "features", None)
        if isinstance(progression_features, list):
            for feature in progression_features:
                recharge_on = (
                    feature.get("recharge_on", "none")
                    if isinstance(feature, dict)
                    else _get(feature, "recharge_on", "none")
                )
                recharge_on = _normalize_trigger(str(recharge_on))
                matches = recharge_on == trigger or (
                    trigger == "long_rest" and recharge_on in ("short_rest", "long_rest")
                )
                if not matches:
                    continue
                if isinstance(feature, dict):
                    maximum = feature.get("max_uses")
                    if isinstance(maximum, int):
                        feature["uses_remaining"] = maximum
                elif hasattr(feature, "restore"):
                    feature.restore()

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": next((v for k, v in sources if k == "character"), None),
        "npc_profile": next((v for k, v in sources if k == "npc_profile"), None),
    }


__all__ = [
    "resolve_check",
    "resolve_save",
    "resolve_spell",
    "resolve_resource",
    "recharge_resources",
]
