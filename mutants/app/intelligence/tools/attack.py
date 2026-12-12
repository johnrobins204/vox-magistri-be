# app/intelligence/tools/attack.py
"""
`/attack` tool: one weapon attack roll and, on a hit, its damage (REQ-0022, SPEC-0017 WP-3).

Parsing and lookup are pure and run before any rng call. The character is read through
character_mods only; weapons come from context["reference"]["weapons"] (PAT-ARCH-006).
Attack rolls use roll.evaluate, so the rng is only asked for randint(1, sides).
"""

import random
import re
from typing import Any

from app.intelligence.character_mods import (
    ability_modifiers,
    require_character,
    weapon_ability,
)
from app.intelligence.tools import ToolError
from app.intelligence.tools.roll import MAX_DICE_PER_TERM, MAX_SIDES, MIN_SIDES, evaluate
from app.services.action_economy.action_economy_transitions import ActionEconomyError

NAME = "attack"
DESCRIPTION = "Make an attack with a weapon."

_DEFAULT_RNG = random.Random()

USAGE = "Usage: /attack <weapon> [vs <AC>]: the player is making an attack. "
HELP = (
    "Rolls 1d20 plus the weapon's ability modifier from your session character: "
    "STR, or DEX for Finesse weapons (the better of STR and DEX) and Ammunition weapons. "
    "A natural 20 is a critical hit and doubles the weapon's damage dice (flat damage is not doubled). "
    "A natural 1 always misses. With vs <AC> the attack hits when the total meets or beats AC; "
    "without it the DM decides. Damage is rolled only on a hit. "
    "A proficiency bonus and spell attacks are out of scope."
)

_CATALOG_MISSING = "The weapon catalog is empty or unavailable."
_AC_RE = re.compile(r"[0-9]{1,3}")
_VS_RE = re.compile(r"(?:^|(?<=\s))vs(?=\s|$)", re.IGNORECASE)
_DICE_RE = re.compile(r"([0-9]{1,2})?d([0-9]{1,3})")
_FLAT_RE = re.compile(r"[0-9]{1,3}")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run__mutmut)
def run(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_orig(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_1(args: str, context: dict) -> dict[str, Any]:
    if args.strip().upper() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_2(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() != "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_3(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "XXhelpXX":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_4(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "HELP":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_5(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"XXtextXX": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_6(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"TEXT": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_7(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "XXmetaXX": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_8(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "META": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_9(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"XXtoolXX": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_10(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"TOOL": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_11(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "XXhelpXX": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_12(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "HELP": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_13(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": False}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_14(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = None
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_15(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(None)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_16(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = None
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_17(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(None, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_18(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, None)
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_19(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(_catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_20(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, )
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_21(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(None))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_22(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(None)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_23(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = None
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_24(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(None)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_25(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = None
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_26(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(None, ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_27(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), None)
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_28(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_29(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), )
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_30(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(None), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_31(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(None))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_32(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = None
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_33(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(None, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_34(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, None)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_35(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_36(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, )
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_37(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = None
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_38(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get(None)
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_39(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("XXrngXX")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_40(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("RNG")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_41(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is not None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_42(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = None

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_43(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = None
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_44(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(None, rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_45(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", None)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_46(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_47(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", )
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_48(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(None)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_49(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = None
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_50(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["XXmetaXX"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_51(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["META"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_52(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["XXtermsXX"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_53(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["TERMS"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_54(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][1]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_55(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["XXrollsXX"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_56(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["ROLLS"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_57(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][1]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_58(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = None
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_59(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["XXmetaXX"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_60(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["META"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_61(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["XXtotalXX"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_62(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["TOTAL"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_63(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = None
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_64(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat != 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_65(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 21
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_66(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = None

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_67(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(None, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_68(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, None, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_69(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, None)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_70(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_71(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_72(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, )

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_73(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = ""
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_74(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = ""
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_75(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is not True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_76(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is False:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_77(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = None
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_78(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(None, rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_79(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), None)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_80(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_81(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), )
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_82(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(None, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_83(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, None, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_84(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, None), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_85(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_86(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_87(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, ), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_88(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = None

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_89(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(None, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_90(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, None)

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_91(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_92(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, )

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_93(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(1, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_94(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["XXmetaXX"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_95(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["META"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_96(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["XXtotalXX"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_97(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["TOTAL"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_98(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = None
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_99(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_100(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text = f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_101(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text -= f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_102(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text = f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_103(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text -= f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_104(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['XXtextXX']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_105(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['TEXT']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_106(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(None, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_107(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, None, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_108(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, None)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_109(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_110(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_111(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, )}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_112(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_113(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text = f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_114(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text -= f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_115(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['XXtextXX']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_116(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['TEXT']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_117(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = ""
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_118(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) or damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_119(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True or isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_120(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None or hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_121(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_122(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is not True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_123(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is False and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_124(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage >= 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_125(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 1:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_126(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = None
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_127(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "XXkindXX": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_128(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "KIND": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_129(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "XXcombat.damageXX",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_130(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "COMBAT.DAMAGE",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_131(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "XXamountXX": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_132(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "AMOUNT": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_133(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "XXtarget_idXX": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_134(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "TARGET_ID": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_135(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0) or context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_136(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True or (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_137(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is not True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_138(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is False
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_139(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) and damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_140(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_141(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage < 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_142(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 1)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_143(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get(None) is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_144(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("XXaction_economyXX") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_145(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("ACTION_ECONOMY") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_146(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_147(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError(None)

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_148(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("XXDamage must be a positive integer.XX")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_149(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_150(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("DAMAGE MUST BE A POSITIVE INTEGER.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_151(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "XXtextXX": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_152(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "TEXT": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_153(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "XXmetaXX": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_154(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "META": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_155(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "XXtoolXX": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_156(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "TOOL": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_157(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "XXweaponXX": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_158(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "WEAPON": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_159(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "XXweapon_idXX": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_160(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "WEAPON_ID": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_161(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "XXabilityXX": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_162(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ABILITY": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_163(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "XXmodifierXX": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_164(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "MODIFIER": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_165(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "XXacXX": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_166(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "AC": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_167(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "XXattack_rollXX": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_168(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "ATTACK_ROLL": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_169(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "XXattack_totalXX": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_170(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "ATTACK_TOTAL": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_171(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "XXhitXX": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_172(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "HIT": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_173(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "XXcriticalXX": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_174(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "CRITICAL": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_175(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "XXdamageXX": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_176(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "DAMAGE": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_177(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "XXdamage_expressionXX": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_178(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "DAMAGE_EXPRESSION": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_179(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if (damage_roll is None) and False else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_180(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if (damage_roll is None) or True else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_181(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is not None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_182(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["XXmetaXX"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_183(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["META"]["expression"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_184(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["XXexpressionXX"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_185(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["EXPRESSION"],
            "committed": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_186(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "XXcommittedXX": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_187(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "COMMITTED": False,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_188(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": True,
            "audit_id": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_189(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "XXaudit_idXX": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_190(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "AUDIT_ID": None,
            "pending_effect": pending_effect,
        },
    }


def x_run__mutmut_191(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "XXpending_effectXX": pending_effect,
        },
    }


def x_run__mutmut_192(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == 20
    hit = _hit(nat, total, ac)

    damage = None
    damage_roll = None
    if hit is True:
        damage_roll = evaluate(damage_expression(weapon.damage_dice, modifier, critical), rng)
        damage = max(0, damage_roll["meta"]["total"])

    text = f"{weapon.name} ({ability} {modifier:+d})"
    if ac is not None:
        text += f" vs {ac}"
    text += f": {attack['text']}. {_verdict(nat, hit, critical)}"
    if damage_roll is not None:
        text += f" Damage: {damage_roll['text']}."

    pending_effect = None
    if pending_target is not None and hit is True and isinstance(damage, int) and damage > 0:
        pending_effect = {
            "kind": "combat.damage",
            "amount": damage,
            "target_id": pending_target,
        }
    elif (
        hit is True
        and (not isinstance(damage, int) or damage <= 0)
        and context.get("action_economy") is not None
    ):
        raise ToolError("Damage must be a positive integer.")

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "attack_roll": nat,
            "attack_total": total,
            "hit": hit,
            "critical": critical,
            "damage": damage,
            "damage_expression": None if damage_roll is None else damage_roll["meta"]["expression"],
            "committed": False,
            "audit_id": None,
            "PENDING_EFFECT": pending_effect,
        },
    }

mutants_x_run__mutmut['_mutmut_orig'] = x_run__mutmut_orig # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_1'] = x_run__mutmut_1 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_2'] = x_run__mutmut_2 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_3'] = x_run__mutmut_3 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_4'] = x_run__mutmut_4 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_5'] = x_run__mutmut_5 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_6'] = x_run__mutmut_6 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_7'] = x_run__mutmut_7 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_8'] = x_run__mutmut_8 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_9'] = x_run__mutmut_9 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_10'] = x_run__mutmut_10 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_11'] = x_run__mutmut_11 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_12'] = x_run__mutmut_12 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_13'] = x_run__mutmut_13 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_14'] = x_run__mutmut_14 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_15'] = x_run__mutmut_15 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_16'] = x_run__mutmut_16 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_17'] = x_run__mutmut_17 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_18'] = x_run__mutmut_18 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_19'] = x_run__mutmut_19 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_20'] = x_run__mutmut_20 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_21'] = x_run__mutmut_21 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_22'] = x_run__mutmut_22 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_23'] = x_run__mutmut_23 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_24'] = x_run__mutmut_24 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_25'] = x_run__mutmut_25 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_26'] = x_run__mutmut_26 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_27'] = x_run__mutmut_27 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_28'] = x_run__mutmut_28 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_29'] = x_run__mutmut_29 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_30'] = x_run__mutmut_30 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_31'] = x_run__mutmut_31 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_32'] = x_run__mutmut_32 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_33'] = x_run__mutmut_33 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_34'] = x_run__mutmut_34 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_35'] = x_run__mutmut_35 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_36'] = x_run__mutmut_36 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_37'] = x_run__mutmut_37 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_38'] = x_run__mutmut_38 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_39'] = x_run__mutmut_39 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_40'] = x_run__mutmut_40 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_41'] = x_run__mutmut_41 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_42'] = x_run__mutmut_42 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_43'] = x_run__mutmut_43 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_44'] = x_run__mutmut_44 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_45'] = x_run__mutmut_45 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_46'] = x_run__mutmut_46 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_47'] = x_run__mutmut_47 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_48'] = x_run__mutmut_48 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_49'] = x_run__mutmut_49 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_50'] = x_run__mutmut_50 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_51'] = x_run__mutmut_51 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_52'] = x_run__mutmut_52 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_53'] = x_run__mutmut_53 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_54'] = x_run__mutmut_54 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_55'] = x_run__mutmut_55 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_56'] = x_run__mutmut_56 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_57'] = x_run__mutmut_57 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_58'] = x_run__mutmut_58 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_59'] = x_run__mutmut_59 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_60'] = x_run__mutmut_60 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_61'] = x_run__mutmut_61 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_62'] = x_run__mutmut_62 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_63'] = x_run__mutmut_63 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_64'] = x_run__mutmut_64 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_65'] = x_run__mutmut_65 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_66'] = x_run__mutmut_66 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_67'] = x_run__mutmut_67 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_68'] = x_run__mutmut_68 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_69'] = x_run__mutmut_69 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_70'] = x_run__mutmut_70 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_71'] = x_run__mutmut_71 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_72'] = x_run__mutmut_72 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_73'] = x_run__mutmut_73 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_74'] = x_run__mutmut_74 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_75'] = x_run__mutmut_75 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_76'] = x_run__mutmut_76 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_77'] = x_run__mutmut_77 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_78'] = x_run__mutmut_78 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_79'] = x_run__mutmut_79 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_80'] = x_run__mutmut_80 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_81'] = x_run__mutmut_81 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_82'] = x_run__mutmut_82 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_83'] = x_run__mutmut_83 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_84'] = x_run__mutmut_84 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_85'] = x_run__mutmut_85 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_86'] = x_run__mutmut_86 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_87'] = x_run__mutmut_87 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_88'] = x_run__mutmut_88 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_89'] = x_run__mutmut_89 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_90'] = x_run__mutmut_90 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_91'] = x_run__mutmut_91 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_92'] = x_run__mutmut_92 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_93'] = x_run__mutmut_93 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_94'] = x_run__mutmut_94 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_95'] = x_run__mutmut_95 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_96'] = x_run__mutmut_96 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_97'] = x_run__mutmut_97 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_98'] = x_run__mutmut_98 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_99'] = x_run__mutmut_99 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_100'] = x_run__mutmut_100 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_101'] = x_run__mutmut_101 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_102'] = x_run__mutmut_102 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_103'] = x_run__mutmut_103 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_104'] = x_run__mutmut_104 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_105'] = x_run__mutmut_105 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_106'] = x_run__mutmut_106 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_107'] = x_run__mutmut_107 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_108'] = x_run__mutmut_108 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_109'] = x_run__mutmut_109 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_110'] = x_run__mutmut_110 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_111'] = x_run__mutmut_111 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_112'] = x_run__mutmut_112 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_113'] = x_run__mutmut_113 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_114'] = x_run__mutmut_114 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_115'] = x_run__mutmut_115 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_116'] = x_run__mutmut_116 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_117'] = x_run__mutmut_117 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_118'] = x_run__mutmut_118 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_119'] = x_run__mutmut_119 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_120'] = x_run__mutmut_120 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_121'] = x_run__mutmut_121 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_122'] = x_run__mutmut_122 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_123'] = x_run__mutmut_123 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_124'] = x_run__mutmut_124 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_125'] = x_run__mutmut_125 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_126'] = x_run__mutmut_126 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_127'] = x_run__mutmut_127 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_128'] = x_run__mutmut_128 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_129'] = x_run__mutmut_129 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_130'] = x_run__mutmut_130 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_131'] = x_run__mutmut_131 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_132'] = x_run__mutmut_132 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_133'] = x_run__mutmut_133 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_134'] = x_run__mutmut_134 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_135'] = x_run__mutmut_135 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_136'] = x_run__mutmut_136 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_137'] = x_run__mutmut_137 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_138'] = x_run__mutmut_138 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_139'] = x_run__mutmut_139 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_140'] = x_run__mutmut_140 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_141'] = x_run__mutmut_141 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_142'] = x_run__mutmut_142 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_143'] = x_run__mutmut_143 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_144'] = x_run__mutmut_144 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_145'] = x_run__mutmut_145 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_146'] = x_run__mutmut_146 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_147'] = x_run__mutmut_147 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_148'] = x_run__mutmut_148 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_149'] = x_run__mutmut_149 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_150'] = x_run__mutmut_150 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_151'] = x_run__mutmut_151 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_152'] = x_run__mutmut_152 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_153'] = x_run__mutmut_153 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_154'] = x_run__mutmut_154 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_155'] = x_run__mutmut_155 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_156'] = x_run__mutmut_156 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_157'] = x_run__mutmut_157 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_158'] = x_run__mutmut_158 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_159'] = x_run__mutmut_159 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_160'] = x_run__mutmut_160 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_161'] = x_run__mutmut_161 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_162'] = x_run__mutmut_162 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_163'] = x_run__mutmut_163 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_164'] = x_run__mutmut_164 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_165'] = x_run__mutmut_165 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_166'] = x_run__mutmut_166 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_167'] = x_run__mutmut_167 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_168'] = x_run__mutmut_168 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_169'] = x_run__mutmut_169 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_170'] = x_run__mutmut_170 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_171'] = x_run__mutmut_171 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_172'] = x_run__mutmut_172 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_173'] = x_run__mutmut_173 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_174'] = x_run__mutmut_174 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_175'] = x_run__mutmut_175 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_176'] = x_run__mutmut_176 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_177'] = x_run__mutmut_177 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_178'] = x_run__mutmut_178 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_179'] = x_run__mutmut_179 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_180'] = x_run__mutmut_180 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_181'] = x_run__mutmut_181 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_182'] = x_run__mutmut_182 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_183'] = x_run__mutmut_183 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_184'] = x_run__mutmut_184 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_185'] = x_run__mutmut_185 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_186'] = x_run__mutmut_186 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_187'] = x_run__mutmut_187 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_188'] = x_run__mutmut_188 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_189'] = x_run__mutmut_189 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_190'] = x_run__mutmut_190 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_191'] = x_run__mutmut_191 # type: ignore # mutmut generated
mutants_x_run__mutmut['x_run__mutmut_192'] = x_run__mutmut_192 # type: ignore # mutmut generated
mutants_x_preflight__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_preflight__mutmut)
def preflight(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_orig(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_1(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().upper() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_2(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() != "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_3(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "XXhelpXX":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_4(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "HELP":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_5(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"XXtextXX": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_6(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"TEXT": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_7(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "XXmetaXX": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_8(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "META": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_9(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"XXtoolXX": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_10(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"TOOL": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_11(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "XXhelpXX": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_12(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "HELP": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_13(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": False, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_14(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "XXpreflightXX": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_15(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "PREFLIGHT": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_16(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": False}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_17(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = None
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_18(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(None)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_19(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = None
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_20(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(None, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_21(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, None)
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_22(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(_catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_23(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, )
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_24(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(None))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_25(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(None)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_26(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = None
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_27(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(None)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_28(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = None
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_29(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(None, ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_30(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), None)
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_31(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_32(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), )
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_33(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(None), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_34(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(None))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_35(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = None
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_36(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(None, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_37(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, None)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_38(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_39(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, )
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_40(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "XXtextXX": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_41(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "TEXT": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_42(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "XXmetaXX": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_43(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "META": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_44(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "XXtoolXX": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_45(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "TOOL": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_46(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "XXweaponXX": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_47(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "WEAPON": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_48(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "XXweapon_idXX": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_49(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "WEAPON_ID": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_50(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "XXabilityXX": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_51(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ABILITY": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_52(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "XXmodifierXX": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_53(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "MODIFIER": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_54(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "XXacXX": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_55(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "AC": ac,
            "target_id": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_56(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "XXtarget_idXX": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_57(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "TARGET_ID": target,
            "preflight": True,
        },
    }


def x_preflight__mutmut_58(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "XXpreflightXX": True,
        },
    }


def x_preflight__mutmut_59(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "PREFLIGHT": True,
        },
    }


def x_preflight__mutmut_60(args: str, context: dict) -> dict[str, Any]:
    """Validate attack syntax, catalog, character, target and economy without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    character = require_character(context)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    target = _preflight_combat(context, character)
    return {
        "text": f"{weapon.name} ({ability} {modifier:+d})",
        "meta": {
            "tool": NAME,
            "weapon": weapon.name,
            "weapon_id": weapon.id,
            "ability": ability,
            "modifier": modifier,
            "ac": ac,
            "target_id": target,
            "preflight": False,
        },
    }

mutants_x_preflight__mutmut['_mutmut_orig'] = x_preflight__mutmut_orig # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_1'] = x_preflight__mutmut_1 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_2'] = x_preflight__mutmut_2 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_3'] = x_preflight__mutmut_3 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_4'] = x_preflight__mutmut_4 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_5'] = x_preflight__mutmut_5 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_6'] = x_preflight__mutmut_6 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_7'] = x_preflight__mutmut_7 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_8'] = x_preflight__mutmut_8 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_9'] = x_preflight__mutmut_9 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_10'] = x_preflight__mutmut_10 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_11'] = x_preflight__mutmut_11 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_12'] = x_preflight__mutmut_12 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_13'] = x_preflight__mutmut_13 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_14'] = x_preflight__mutmut_14 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_15'] = x_preflight__mutmut_15 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_16'] = x_preflight__mutmut_16 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_17'] = x_preflight__mutmut_17 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_18'] = x_preflight__mutmut_18 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_19'] = x_preflight__mutmut_19 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_20'] = x_preflight__mutmut_20 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_21'] = x_preflight__mutmut_21 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_22'] = x_preflight__mutmut_22 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_23'] = x_preflight__mutmut_23 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_24'] = x_preflight__mutmut_24 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_25'] = x_preflight__mutmut_25 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_26'] = x_preflight__mutmut_26 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_27'] = x_preflight__mutmut_27 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_28'] = x_preflight__mutmut_28 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_29'] = x_preflight__mutmut_29 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_30'] = x_preflight__mutmut_30 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_31'] = x_preflight__mutmut_31 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_32'] = x_preflight__mutmut_32 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_33'] = x_preflight__mutmut_33 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_34'] = x_preflight__mutmut_34 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_35'] = x_preflight__mutmut_35 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_36'] = x_preflight__mutmut_36 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_37'] = x_preflight__mutmut_37 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_38'] = x_preflight__mutmut_38 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_39'] = x_preflight__mutmut_39 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_40'] = x_preflight__mutmut_40 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_41'] = x_preflight__mutmut_41 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_42'] = x_preflight__mutmut_42 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_43'] = x_preflight__mutmut_43 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_44'] = x_preflight__mutmut_44 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_45'] = x_preflight__mutmut_45 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_46'] = x_preflight__mutmut_46 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_47'] = x_preflight__mutmut_47 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_48'] = x_preflight__mutmut_48 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_49'] = x_preflight__mutmut_49 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_50'] = x_preflight__mutmut_50 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_51'] = x_preflight__mutmut_51 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_52'] = x_preflight__mutmut_52 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_53'] = x_preflight__mutmut_53 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_54'] = x_preflight__mutmut_54 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_55'] = x_preflight__mutmut_55 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_56'] = x_preflight__mutmut_56 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_57'] = x_preflight__mutmut_57 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_58'] = x_preflight__mutmut_58 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_59'] = x_preflight__mutmut_59 # type: ignore # mutmut generated
mutants_x_preflight__mutmut['x_preflight__mutmut_60'] = x_preflight__mutmut_60 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_damage_expression__mutmut)
def damage_expression(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_orig(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_1(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = None
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_2(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(None)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_3(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_4(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(None)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_5(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = None
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_6(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) / (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_7(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(None) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_8(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) and 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_9(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(None) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_10(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(2) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_11(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 2) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_12(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if (critical) and False else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_13(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if (critical) or True else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_14(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (3 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_15(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 2)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def x_damage_expression__mutmut_16(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(None)}{_signed(modifier)}"


def x_damage_expression__mutmut_17(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(3)}{_signed(modifier)}"


def x_damage_expression__mutmut_18(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(None)}"

mutants_x_damage_expression__mutmut['_mutmut_orig'] = x_damage_expression__mutmut_orig # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_1'] = x_damage_expression__mutmut_1 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_2'] = x_damage_expression__mutmut_2 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_3'] = x_damage_expression__mutmut_3 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_4'] = x_damage_expression__mutmut_4 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_5'] = x_damage_expression__mutmut_5 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_6'] = x_damage_expression__mutmut_6 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_7'] = x_damage_expression__mutmut_7 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_8'] = x_damage_expression__mutmut_8 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_9'] = x_damage_expression__mutmut_9 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_10'] = x_damage_expression__mutmut_10 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_11'] = x_damage_expression__mutmut_11 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_12'] = x_damage_expression__mutmut_12 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_13'] = x_damage_expression__mutmut_13 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_14'] = x_damage_expression__mutmut_14 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_15'] = x_damage_expression__mutmut_15 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_16'] = x_damage_expression__mutmut_16 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_17'] = x_damage_expression__mutmut_17 # type: ignore # mutmut generated
mutants_x_damage_expression__mutmut['x_damage_expression__mutmut_18'] = x_damage_expression__mutmut_18 # type: ignore # mutmut generated
mutants_x__signed__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__signed__mutmut)
def _signed(modifier: int) -> str:
    return f"{modifier:+d}" if modifier else ""


def x__signed__mutmut_orig(modifier: int) -> str:
    return f"{modifier:+d}" if modifier else ""


def x__signed__mutmut_1(modifier: int) -> str:
    return f"{modifier:+d}" if (modifier) and False else ""


def x__signed__mutmut_2(modifier: int) -> str:
    return f"{modifier:+d}" if (modifier) or True else ""


def x__signed__mutmut_3(modifier: int) -> str:
    return f"{modifier:+d}" if modifier else "XXXX"

mutants_x__signed__mutmut['_mutmut_orig'] = x__signed__mutmut_orig # type: ignore # mutmut generated
mutants_x__signed__mutmut['x__signed__mutmut_1'] = x__signed__mutmut_1 # type: ignore # mutmut generated
mutants_x__signed__mutmut['x__signed__mutmut_2'] = x__signed__mutmut_2 # type: ignore # mutmut generated
mutants_x__signed__mutmut['x__signed__mutmut_3'] = x__signed__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse__mutmut)
def _parse(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_orig(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_1(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = None
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_2(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_3(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(None)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_4(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = None
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_5(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(None)
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_6(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(None))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_7(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_8(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = None
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_9(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[+1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_10(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-2]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_11(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = None
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_12(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = None
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_13(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name and _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_14(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_15(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(None) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_16(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is not None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_17(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(None)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_18(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = None
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_19(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(None)
    if not 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_20(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if 1 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_21(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 2 <= ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_22(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 < ac <= 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_23(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac < 40:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_24(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 41:
        raise ToolError(HELP)
    return name, ac


def x__parse__mutmut_25(args: str) -> tuple[str, int | None]:
    """Returns (weapon name, AC or None). Every parse failure is a usage error."""
    text = args.strip()
    if not text:
        raise ToolError(HELP)
    matches = list(_VS_RE.finditer(text))
    if not matches:
        return text, None
    match = matches[-1]
    name = text[: match.start()].strip()
    ac_text = text[match.end() :].strip()
    if not name or _AC_RE.fullmatch(ac_text) is None:
        raise ToolError(HELP)
    ac = int(ac_text)
    if not 1 <= ac <= 40:
        raise ToolError(None)
    return name, ac

mutants_x__parse__mutmut['_mutmut_orig'] = x__parse__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_1'] = x__parse__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_2'] = x__parse__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_3'] = x__parse__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_4'] = x__parse__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_5'] = x__parse__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_6'] = x__parse__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_7'] = x__parse__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_8'] = x__parse__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_9'] = x__parse__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_10'] = x__parse__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_11'] = x__parse__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_12'] = x__parse__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_13'] = x__parse__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_14'] = x__parse__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_15'] = x__parse__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_16'] = x__parse__mutmut_16 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_17'] = x__parse__mutmut_17 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_18'] = x__parse__mutmut_18 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_19'] = x__parse__mutmut_19 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_20'] = x__parse__mutmut_20 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_21'] = x__parse__mutmut_21 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_22'] = x__parse__mutmut_22 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_23'] = x__parse__mutmut_23 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_24'] = x__parse__mutmut_24 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_25'] = x__parse__mutmut_25 # type: ignore # mutmut generated
mutants_x__catalog__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__catalog__mutmut)
def _catalog(context: dict) -> list:
    reference = context.get("reference") or {}
    return reference.get("weapons") or []


def x__catalog__mutmut_orig(context: dict) -> list:
    reference = context.get("reference") or {}
    return reference.get("weapons") or []


def x__catalog__mutmut_1(context: dict) -> list:
    reference = None
    return reference.get("weapons") or []


def x__catalog__mutmut_2(context: dict) -> list:
    reference = context.get("reference") and {}
    return reference.get("weapons") or []


def x__catalog__mutmut_3(context: dict) -> list:
    reference = context.get(None) or {}
    return reference.get("weapons") or []


def x__catalog__mutmut_4(context: dict) -> list:
    reference = context.get("XXreferenceXX") or {}
    return reference.get("weapons") or []


def x__catalog__mutmut_5(context: dict) -> list:
    reference = context.get("REFERENCE") or {}
    return reference.get("weapons") or []


def x__catalog__mutmut_6(context: dict) -> list:
    reference = context.get("reference") or {}
    return reference.get("weapons") and []


def x__catalog__mutmut_7(context: dict) -> list:
    reference = context.get("reference") or {}
    return reference.get(None) or []


def x__catalog__mutmut_8(context: dict) -> list:
    reference = context.get("reference") or {}
    return reference.get("XXweaponsXX") or []


def x__catalog__mutmut_9(context: dict) -> list:
    reference = context.get("reference") or {}
    return reference.get("WEAPONS") or []

mutants_x__catalog__mutmut['_mutmut_orig'] = x__catalog__mutmut_orig # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_1'] = x__catalog__mutmut_1 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_2'] = x__catalog__mutmut_2 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_3'] = x__catalog__mutmut_3 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_4'] = x__catalog__mutmut_4 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_5'] = x__catalog__mutmut_5 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_6'] = x__catalog__mutmut_6 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_7'] = x__catalog__mutmut_7 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_8'] = x__catalog__mutmut_8 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_9'] = x__catalog__mutmut_9 # type: ignore # mutmut generated
mutants_x__norm__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__norm__mutmut)
def _norm(text: str) -> str:
    return re.sub(r"[\W_]+", " ", text.casefold()).strip()


def x__norm__mutmut_orig(text: str) -> str:
    return re.sub(r"[\W_]+", " ", text.casefold()).strip()


def x__norm__mutmut_1(text: str) -> str:
    return re.sub(None, " ", text.casefold()).strip()


def x__norm__mutmut_2(text: str) -> str:
    return re.sub(r"[\W_]+", None, text.casefold()).strip()


def x__norm__mutmut_3(text: str) -> str:
    return re.sub(r"[\W_]+", " ", None).strip()


def x__norm__mutmut_4(text: str) -> str:
    return re.sub(" ", text.casefold()).strip()


def x__norm__mutmut_5(text: str) -> str:
    return re.sub(r"[\W_]+", text.casefold()).strip()


def x__norm__mutmut_6(text: str) -> str:
    return re.sub(r"[\W_]+", " ", ).strip()


def x__norm__mutmut_7(text: str) -> str:
    return re.sub(r"XX[\W_]+XX", " ", text.casefold()).strip()


def x__norm__mutmut_8(text: str) -> str:
    return re.sub(r"[\W_]+", "XX XX", text.casefold()).strip()

mutants_x__norm__mutmut['_mutmut_orig'] = x__norm__mutmut_orig # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_1'] = x__norm__mutmut_1 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_2'] = x__norm__mutmut_2 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_3'] = x__norm__mutmut_3 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_4'] = x__norm__mutmut_4 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_5'] = x__norm__mutmut_5 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_6'] = x__norm__mutmut_6 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_7'] = x__norm__mutmut_7 # type: ignore # mutmut generated
mutants_x__norm__mutmut['x__norm__mutmut_8'] = x__norm__mutmut_8 # type: ignore # mutmut generated
mutants_x__lookup__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__lookup__mutmut)
def _lookup(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_orig(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_1(name: str, weapons: list):
    if weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_2(name: str, weapons: list):
    if not weapons:
        raise ToolError(None)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_3(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = None
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_4(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(None)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_5(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = None
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_6(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(None)
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_7(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_8(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = None
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_9(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(None) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_10(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) != query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_11(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_12(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = None
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_13(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query not in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_14(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(None)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_15(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_16(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) >= 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_17(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 2:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_18(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = None
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_19(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted(None)[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_20(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:6]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_21(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            None
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_22(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(None)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_23(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {"XX, XX".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_24(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(None, key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_25(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=None)


def x__lookup__mutmut_26(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(key=lambda w: (w.edition != "5.5e", w.third_party, w.id))


def x__lookup__mutmut_27(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, )


def x__lookup__mutmut_28(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: None)


def x__lookup__mutmut_29(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition == "5.5e", w.third_party, w.id))


def x__lookup__mutmut_30(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "XX5.5eXX", w.third_party, w.id))


def x__lookup__mutmut_31(name: str, weapons: list):
    if not weapons:
        raise ToolError(_CATALOG_MISSING)
    query = _norm(name)
    unknown = ToolError(f'Unknown weapon "{name}". Check the spelling or use a more exact name.')
    if not query:
        raise unknown
    candidates = [w for w in weapons if _norm(w.name) == query]
    if not candidates:
        candidates = [w for w in weapons if query in _norm(w.name)]
    if not candidates:
        raise unknown
    if len({_norm(w.name) for w in candidates}) > 1:
        labels = sorted({w.name for w in candidates})[:5]
        raise ToolError(
            f'"{name}" matches several weapons: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda w: (w.edition != "5.5E", w.third_party, w.id))

mutants_x__lookup__mutmut['_mutmut_orig'] = x__lookup__mutmut_orig # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_1'] = x__lookup__mutmut_1 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_2'] = x__lookup__mutmut_2 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_3'] = x__lookup__mutmut_3 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_4'] = x__lookup__mutmut_4 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_5'] = x__lookup__mutmut_5 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_6'] = x__lookup__mutmut_6 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_7'] = x__lookup__mutmut_7 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_8'] = x__lookup__mutmut_8 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_9'] = x__lookup__mutmut_9 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_10'] = x__lookup__mutmut_10 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_11'] = x__lookup__mutmut_11 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_12'] = x__lookup__mutmut_12 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_13'] = x__lookup__mutmut_13 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_14'] = x__lookup__mutmut_14 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_15'] = x__lookup__mutmut_15 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_16'] = x__lookup__mutmut_16 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_17'] = x__lookup__mutmut_17 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_18'] = x__lookup__mutmut_18 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_19'] = x__lookup__mutmut_19 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_20'] = x__lookup__mutmut_20 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_21'] = x__lookup__mutmut_21 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_22'] = x__lookup__mutmut_22 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_23'] = x__lookup__mutmut_23 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_24'] = x__lookup__mutmut_24 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_25'] = x__lookup__mutmut_25 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_26'] = x__lookup__mutmut_26 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_27'] = x__lookup__mutmut_27 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_28'] = x__lookup__mutmut_28 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_29'] = x__lookup__mutmut_29 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_30'] = x__lookup__mutmut_30 # type: ignore # mutmut generated
mutants_x__lookup__mutmut['x__lookup__mutmut_31'] = x__lookup__mutmut_31 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__check_damage__mutmut)
def _check_damage(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_orig(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_1(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = None
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_2(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = None
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_3(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is not None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_4(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(None)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_5(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = None
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_6(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(None)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_7(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_8(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = None
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_9(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(None)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_10(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) and 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_11(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(None) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_12(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(2) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_13(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 2)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_14(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = None
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_15(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(None)
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_16(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(None))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_17(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(3))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_18(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_19(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM or MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_20(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count or 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_21(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (2 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_22(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 < count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_23(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 / count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_24(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 3 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_25(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count < MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_26(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES < sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_27(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides < MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_28(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(None)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def x__check_damage__mutmut_29(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(None) is None:
        raise ToolError(message)


def x__check_damage__mutmut_30(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is not None:
        raise ToolError(message)


def x__check_damage__mutmut_31(weapon) -> None:
    """Reject damage_dice the roll parser would refuse, before the attack is rolled."""
    damage_dice = weapon.damage_dice
    message = f"{weapon.name} has no usable damage dice in the weapon catalog."
    if damage_dice is None:
        raise ToolError(message)
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is not None:
        count = int(dice.group(1) or 1)
        sides = int(dice.group(2))
        if not (1 <= count and 2 * count <= MAX_DICE_PER_TERM and MIN_SIDES <= sides <= MAX_SIDES):
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(None)

mutants_x__check_damage__mutmut['_mutmut_orig'] = x__check_damage__mutmut_orig # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_1'] = x__check_damage__mutmut_1 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_2'] = x__check_damage__mutmut_2 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_3'] = x__check_damage__mutmut_3 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_4'] = x__check_damage__mutmut_4 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_5'] = x__check_damage__mutmut_5 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_6'] = x__check_damage__mutmut_6 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_7'] = x__check_damage__mutmut_7 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_8'] = x__check_damage__mutmut_8 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_9'] = x__check_damage__mutmut_9 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_10'] = x__check_damage__mutmut_10 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_11'] = x__check_damage__mutmut_11 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_12'] = x__check_damage__mutmut_12 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_13'] = x__check_damage__mutmut_13 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_14'] = x__check_damage__mutmut_14 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_15'] = x__check_damage__mutmut_15 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_16'] = x__check_damage__mutmut_16 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_17'] = x__check_damage__mutmut_17 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_18'] = x__check_damage__mutmut_18 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_19'] = x__check_damage__mutmut_19 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_20'] = x__check_damage__mutmut_20 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_21'] = x__check_damage__mutmut_21 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_22'] = x__check_damage__mutmut_22 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_23'] = x__check_damage__mutmut_23 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_24'] = x__check_damage__mutmut_24 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_25'] = x__check_damage__mutmut_25 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_26'] = x__check_damage__mutmut_26 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_27'] = x__check_damage__mutmut_27 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_28'] = x__check_damage__mutmut_28 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_29'] = x__check_damage__mutmut_29 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_30'] = x__check_damage__mutmut_30 # type: ignore # mutmut generated
mutants_x__check_damage__mutmut['x__check_damage__mutmut_31'] = x__check_damage__mutmut_31 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__preflight_combat__mutmut)
def _preflight_combat(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_orig(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_1(context: dict, character) -> str | None:
    economy = None
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_2(context: dict, character) -> str | None:
    economy = context.get(None)
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_3(context: dict, character) -> str | None:
    economy = context.get("XXaction_economyXX")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_4(context: dict, character) -> str | None:
    economy = context.get("ACTION_ECONOMY")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_5(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is not None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_6(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = None
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_7(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get(None)
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_8(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("XXtarget_idXX")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_9(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("TARGET_ID")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_10(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) and not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_11(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_12(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_13(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = None
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_14(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get(None)
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_15(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("XXsession_idXX")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_16(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("SESSION_ID")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_17(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = None
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_18(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get(None)
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_19(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("XXstoreXX")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_20(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("STORE")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_21(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) and not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_22(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_23(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_24(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError(None)
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_25(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("XXSession not found.XX")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_26(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_27(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("SESSION NOT FOUND.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_28(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) and not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_29(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_30(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_31(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError(None)
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_32(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("XXTarget not found.XX")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_33(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_34(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("TARGET NOT FOUND.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_35(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is not None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_36(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = None
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_37(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(None)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_38(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is not None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_39(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError(None)
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_40(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("XXTarget not found.XX")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_41(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_42(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("TARGET NOT FOUND.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_43(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get(None) is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_44(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("XXactiveXX") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_45(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("ACTIVE") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_46(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_47(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not False:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_48(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError(None)
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_49(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("XXEncounter is not active.XX")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_50(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_51(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("ENCOUNTER IS NOT ACTIVE.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_52(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = None
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_53(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") and []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_54(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get(None) or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_55(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("XXparticipantsXX") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_56(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("PARTICIPANTS") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_57(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_58(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(None):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_59(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get(None) == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_60(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("XXidXX") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_61(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("ID") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_62(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") != target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_63(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError(None)
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_64(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("XXTarget not found.XX")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_65(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_66(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("TARGET NOT FOUND.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_67(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = None
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_68(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get(None)
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_69(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("XXactor_idXX")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_70(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("ACTOR_ID")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_71(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) and not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_72(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_73(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_74(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = None
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_75(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get(None)
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_76(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("XXactive_participant_idXX")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_77(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("ACTIVE_PARTICIPANT_ID")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_78(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) and not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_79(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_80(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_81(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError(None)
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_82(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("XXActor not found.XX")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_83(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_84(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("ACTOR NOT FOUND.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_85(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_86(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(None):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_87(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get(None) == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_88(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("XXidXX") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_89(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("ID") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_90(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") != actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_91(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError(None)

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_92(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("XXActor not found.XX")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_93(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_94(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("ACTOR NOT FOUND.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_95(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = None
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_96(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(None)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_97(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = None
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_98(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=None,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_99(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset=None,
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_100(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=None,
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_101(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_102(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_103(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_104(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="XX5.5eXX",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_105(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5E",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_106(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"XXkindXX": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_107(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"KIND": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_108(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "XXactionXX", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_109(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "ACTION", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_110(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "XXaction_idXX": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_111(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "ACTION_ID": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_112(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "XXattackXX"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_113(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "ATTACK"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_114(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            None,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_115(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            None,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_116(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=None,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_117(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=None,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_118(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_119(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_120(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_121(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_122(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=True,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    return target_id


def x__preflight_combat__mutmut_123(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(None) from exc
    return target_id


def x__preflight_combat__mutmut_124(context: dict, character) -> str | None:
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    store = context.get("store")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id:
        raise ToolError("Target not found.")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    if not any(participant.get("id") == target_id for participant in participants):
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id:
        raise ToolError("Actor not found.")
    if not any(participant.get("id") == actor_id for participant in participants):
        raise ToolError("Actor not found.")

    from app.models.encounter import EncounterState
    from app.schemas.action_economy import ActionEconomyPlan

    encounter_model = EncounterState.model_validate(encounter)
    try:
        plan = ActionEconomyPlan(
            actor_id=actor_id,
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        economy.preview(
            plan,
            encounter_model,
            character=character,
            resolve=False,
        )
    except (ActionEconomyError, KeyError, ValueError) as exc:
        raise ToolError(str(None)) from exc
    return target_id

mutants_x__preflight_combat__mutmut['_mutmut_orig'] = x__preflight_combat__mutmut_orig # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_1'] = x__preflight_combat__mutmut_1 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_2'] = x__preflight_combat__mutmut_2 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_3'] = x__preflight_combat__mutmut_3 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_4'] = x__preflight_combat__mutmut_4 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_5'] = x__preflight_combat__mutmut_5 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_6'] = x__preflight_combat__mutmut_6 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_7'] = x__preflight_combat__mutmut_7 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_8'] = x__preflight_combat__mutmut_8 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_9'] = x__preflight_combat__mutmut_9 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_10'] = x__preflight_combat__mutmut_10 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_11'] = x__preflight_combat__mutmut_11 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_12'] = x__preflight_combat__mutmut_12 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_13'] = x__preflight_combat__mutmut_13 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_14'] = x__preflight_combat__mutmut_14 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_15'] = x__preflight_combat__mutmut_15 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_16'] = x__preflight_combat__mutmut_16 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_17'] = x__preflight_combat__mutmut_17 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_18'] = x__preflight_combat__mutmut_18 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_19'] = x__preflight_combat__mutmut_19 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_20'] = x__preflight_combat__mutmut_20 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_21'] = x__preflight_combat__mutmut_21 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_22'] = x__preflight_combat__mutmut_22 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_23'] = x__preflight_combat__mutmut_23 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_24'] = x__preflight_combat__mutmut_24 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_25'] = x__preflight_combat__mutmut_25 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_26'] = x__preflight_combat__mutmut_26 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_27'] = x__preflight_combat__mutmut_27 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_28'] = x__preflight_combat__mutmut_28 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_29'] = x__preflight_combat__mutmut_29 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_30'] = x__preflight_combat__mutmut_30 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_31'] = x__preflight_combat__mutmut_31 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_32'] = x__preflight_combat__mutmut_32 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_33'] = x__preflight_combat__mutmut_33 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_34'] = x__preflight_combat__mutmut_34 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_35'] = x__preflight_combat__mutmut_35 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_36'] = x__preflight_combat__mutmut_36 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_37'] = x__preflight_combat__mutmut_37 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_38'] = x__preflight_combat__mutmut_38 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_39'] = x__preflight_combat__mutmut_39 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_40'] = x__preflight_combat__mutmut_40 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_41'] = x__preflight_combat__mutmut_41 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_42'] = x__preflight_combat__mutmut_42 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_43'] = x__preflight_combat__mutmut_43 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_44'] = x__preflight_combat__mutmut_44 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_45'] = x__preflight_combat__mutmut_45 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_46'] = x__preflight_combat__mutmut_46 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_47'] = x__preflight_combat__mutmut_47 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_48'] = x__preflight_combat__mutmut_48 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_49'] = x__preflight_combat__mutmut_49 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_50'] = x__preflight_combat__mutmut_50 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_51'] = x__preflight_combat__mutmut_51 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_52'] = x__preflight_combat__mutmut_52 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_53'] = x__preflight_combat__mutmut_53 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_54'] = x__preflight_combat__mutmut_54 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_55'] = x__preflight_combat__mutmut_55 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_56'] = x__preflight_combat__mutmut_56 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_57'] = x__preflight_combat__mutmut_57 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_58'] = x__preflight_combat__mutmut_58 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_59'] = x__preflight_combat__mutmut_59 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_60'] = x__preflight_combat__mutmut_60 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_61'] = x__preflight_combat__mutmut_61 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_62'] = x__preflight_combat__mutmut_62 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_63'] = x__preflight_combat__mutmut_63 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_64'] = x__preflight_combat__mutmut_64 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_65'] = x__preflight_combat__mutmut_65 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_66'] = x__preflight_combat__mutmut_66 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_67'] = x__preflight_combat__mutmut_67 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_68'] = x__preflight_combat__mutmut_68 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_69'] = x__preflight_combat__mutmut_69 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_70'] = x__preflight_combat__mutmut_70 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_71'] = x__preflight_combat__mutmut_71 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_72'] = x__preflight_combat__mutmut_72 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_73'] = x__preflight_combat__mutmut_73 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_74'] = x__preflight_combat__mutmut_74 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_75'] = x__preflight_combat__mutmut_75 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_76'] = x__preflight_combat__mutmut_76 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_77'] = x__preflight_combat__mutmut_77 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_78'] = x__preflight_combat__mutmut_78 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_79'] = x__preflight_combat__mutmut_79 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_80'] = x__preflight_combat__mutmut_80 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_81'] = x__preflight_combat__mutmut_81 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_82'] = x__preflight_combat__mutmut_82 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_83'] = x__preflight_combat__mutmut_83 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_84'] = x__preflight_combat__mutmut_84 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_85'] = x__preflight_combat__mutmut_85 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_86'] = x__preflight_combat__mutmut_86 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_87'] = x__preflight_combat__mutmut_87 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_88'] = x__preflight_combat__mutmut_88 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_89'] = x__preflight_combat__mutmut_89 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_90'] = x__preflight_combat__mutmut_90 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_91'] = x__preflight_combat__mutmut_91 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_92'] = x__preflight_combat__mutmut_92 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_93'] = x__preflight_combat__mutmut_93 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_94'] = x__preflight_combat__mutmut_94 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_95'] = x__preflight_combat__mutmut_95 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_96'] = x__preflight_combat__mutmut_96 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_97'] = x__preflight_combat__mutmut_97 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_98'] = x__preflight_combat__mutmut_98 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_99'] = x__preflight_combat__mutmut_99 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_100'] = x__preflight_combat__mutmut_100 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_101'] = x__preflight_combat__mutmut_101 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_102'] = x__preflight_combat__mutmut_102 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_103'] = x__preflight_combat__mutmut_103 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_104'] = x__preflight_combat__mutmut_104 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_105'] = x__preflight_combat__mutmut_105 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_106'] = x__preflight_combat__mutmut_106 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_107'] = x__preflight_combat__mutmut_107 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_108'] = x__preflight_combat__mutmut_108 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_109'] = x__preflight_combat__mutmut_109 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_110'] = x__preflight_combat__mutmut_110 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_111'] = x__preflight_combat__mutmut_111 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_112'] = x__preflight_combat__mutmut_112 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_113'] = x__preflight_combat__mutmut_113 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_114'] = x__preflight_combat__mutmut_114 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_115'] = x__preflight_combat__mutmut_115 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_116'] = x__preflight_combat__mutmut_116 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_117'] = x__preflight_combat__mutmut_117 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_118'] = x__preflight_combat__mutmut_118 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_119'] = x__preflight_combat__mutmut_119 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_120'] = x__preflight_combat__mutmut_120 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_121'] = x__preflight_combat__mutmut_121 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_122'] = x__preflight_combat__mutmut_122 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_123'] = x__preflight_combat__mutmut_123 # type: ignore # mutmut generated
mutants_x__preflight_combat__mutmut['x__preflight_combat__mutmut_124'] = x__preflight_combat__mutmut_124 # type: ignore # mutmut generated
mutants_x__hit__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__hit__mutmut)
def _hit(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat == 1:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_orig(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat == 1:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_1(nat: int, total: int, ac: int | None) -> bool | None:
    if nat != 20:
        return True
    if nat == 1:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_2(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 21:
        return True
    if nat == 1:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_3(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return False
    if nat == 1:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_4(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat != 1:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_5(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat == 2:
        return False
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_6(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat == 1:
        return True
    if ac is None:
        return None
    return total >= ac


def x__hit__mutmut_7(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat == 1:
        return False
    if ac is not None:
        return None
    return total >= ac


def x__hit__mutmut_8(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == 20:
        return True
    if nat == 1:
        return False
    if ac is None:
        return None
    return total > ac

mutants_x__hit__mutmut['_mutmut_orig'] = x__hit__mutmut_orig # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_1'] = x__hit__mutmut_1 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_2'] = x__hit__mutmut_2 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_3'] = x__hit__mutmut_3 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_4'] = x__hit__mutmut_4 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_5'] = x__hit__mutmut_5 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_6'] = x__hit__mutmut_6 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_7'] = x__hit__mutmut_7 # type: ignore # mutmut generated
mutants_x__hit__mutmut['x__hit__mutmut_8'] = x__hit__mutmut_8 # type: ignore # mutmut generated
mutants_x__verdict__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__verdict__mutmut)
def _verdict(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_orig(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_1(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "XXCritical hit!XX"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_2(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_3(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "CRITICAL HIT!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_4(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat != 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_5(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 2:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_6(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "XXNatural 1: miss.XX"
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_7(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_8(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "NATURAL 1: MISS."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_9(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is not True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_10(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is False:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_11(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "XXHit!XX"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_12(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "hit!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_13(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "HIT!"
    if hit is False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_14(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is not False:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_15(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is True:
        return "Miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_16(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "XXMiss.XX"
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_17(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "miss."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_18(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "MISS."
    return "No AC given: roll the damage after the DM calls a hit."


def x__verdict__mutmut_19(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "XXNo AC given: roll the damage after the DM calls a hit.XX"


def x__verdict__mutmut_20(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "no ac given: roll the damage after the dm calls a hit."


def x__verdict__mutmut_21(nat: int, hit: bool | None, critical: bool) -> str:
    if critical:
        return "Critical hit!"
    if nat == 1:
        return "Natural 1: miss."
    if hit is True:
        return "Hit!"
    if hit is False:
        return "Miss."
    return "NO AC GIVEN: ROLL THE DAMAGE AFTER THE DM CALLS A HIT."

mutants_x__verdict__mutmut['_mutmut_orig'] = x__verdict__mutmut_orig # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_1'] = x__verdict__mutmut_1 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_2'] = x__verdict__mutmut_2 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_3'] = x__verdict__mutmut_3 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_4'] = x__verdict__mutmut_4 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_5'] = x__verdict__mutmut_5 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_6'] = x__verdict__mutmut_6 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_7'] = x__verdict__mutmut_7 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_8'] = x__verdict__mutmut_8 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_9'] = x__verdict__mutmut_9 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_10'] = x__verdict__mutmut_10 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_11'] = x__verdict__mutmut_11 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_12'] = x__verdict__mutmut_12 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_13'] = x__verdict__mutmut_13 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_14'] = x__verdict__mutmut_14 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_15'] = x__verdict__mutmut_15 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_16'] = x__verdict__mutmut_16 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_17'] = x__verdict__mutmut_17 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_18'] = x__verdict__mutmut_18 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_19'] = x__verdict__mutmut_19 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_20'] = x__verdict__mutmut_20 # type: ignore # mutmut generated
mutants_x__verdict__mutmut['x__verdict__mutmut_21'] = x__verdict__mutmut_21 # type: ignore # mutmut generated
