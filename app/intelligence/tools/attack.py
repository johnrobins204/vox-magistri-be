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

from app.constants import RULES
from app.intelligence.character_mods import (
    ability_modifiers,
    require_character,
    weapon_ability,
)
from app.intelligence.tools import ToolError
from app.intelligence.tools.sdk import ToolContext
from app.intelligence.tools.roll import MAX_DICE_PER_TERM, MAX_SIDES, MIN_SIDES, evaluate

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


def run(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    name, ac = _parse(args)
    weapon = _lookup(name, _catalog(context))
    _check_damage(weapon)
    char_ctx = {"character": context.character} if isinstance(context, ToolContext) else context
    character = require_character(char_ctx)
    ability, modifier = weapon_ability(list(weapon.properties), ability_modifiers(character))
    pending_target = _preflight_combat(context, character)
    rng = context.rng if isinstance(context, ToolContext) else context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    attack = evaluate(f"1d20{_signed(modifier)}", rng)
    nat = attack["meta"]["terms"][0]["rolls"][0]
    total = attack["meta"]["total"]
    critical = nat == RULES.d20_nat_crit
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
        and _has_combat(context)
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


def damage_expression(damage_dice: str, modifier: int, critical: bool) -> str:
    """Damage roll for a validated damage_dice string: dice count doubled on a crit, flat unchanged."""
    dice = _DICE_RE.fullmatch(damage_dice)
    if dice is None:
        return f"{damage_dice}{_signed(modifier)}"
    count = int(dice.group(1) or 1) * (2 if critical else 1)
    return f"{count}d{dice.group(2)}{_signed(modifier)}"


def _signed(modifier: int) -> str:
    return f"{modifier:+d}" if modifier else ""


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
    if not 1 <= ac <= RULES.max_ac:
        raise ToolError(HELP)
    return name, ac


def _services(context: ToolContext | dict):
    if isinstance(context, ToolContext):
        return context.services
    return context.get("services")


def _has_combat(context: ToolContext | dict) -> bool:
    services = _services(context)
    if services is not None and getattr(services, "combat", None) is not None:
        return True
    return isinstance(context, dict) and context.get("action_economy") is not None


def _catalog(context: ToolContext | dict) -> list:
    services = _services(context)
    if services is not None and getattr(services, "reference", None) is not None:
        return list(services.reference.weapons())
    if isinstance(context, dict):
        reference = context.get("reference") or {}
        return reference.get("weapons") or []
    return []


def _norm(text: str) -> str:
    return re.sub(r"[\W_]+", " ", text.casefold()).strip()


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
        if count < 1 or 2 * count > MAX_DICE_PER_TERM or sides < MIN_SIDES or sides > MAX_SIDES:
            raise ToolError(message)
    elif _FLAT_RE.fullmatch(damage_dice) is None:
        raise ToolError(message)


def _resolve_combat_actor(
    context: dict,
    encounter: dict,
    target_id: str,
) -> str:
    if encounter.get("active") is not True:
        raise ToolError("Encounter is not active.")
    participants = encounter.get("participants") or []
    participant_ids = {participant.get("id") for participant in participants}
    if target_id not in participant_ids:
        raise ToolError("Target not found.")
    actor_id = context.get("actor_id")
    if not isinstance(actor_id, str) or not actor_id:
        actor_id = encounter.get("active_participant_id")
    if not isinstance(actor_id, str) or not actor_id or actor_id not in participant_ids:
        raise ToolError("Actor not found.")
    return actor_id


def _preview_attack_action(
    economy,
    encounter: dict,
    actor_id: str,
    character,
) -> None:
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
    except (KeyError, ValueError) as exc:
        raise ToolError(str(exc)) from exc
    except Exception as exc:
        if type(exc).__name__ == "ActionEconomyError":
            raise ToolError(str(exc)) from exc
        raise


def _preflight_combat(context: ToolContext | dict, character) -> str | None:
    services = _services(context)
    if services is not None and getattr(services, "combat", None) is not None:
        return services.combat.preflight_attack(character=character)
    if not isinstance(context, dict):
        return None
    economy = context.get("action_economy")
    if economy is None:
        return None
    target_id = context.get("target_id")
    if not isinstance(target_id, str) or not target_id:
        return None
    session_id = context.get("session_id")
    if not isinstance(session_id, str) or not session_id:
        raise ToolError("Session not found.")
    store = context.get("store")
    if store is None:
        return target_id
    encounter = store.get_encounter(session_id)
    if encounter is None:
        raise ToolError("Target not found.")
    actor_id = _resolve_combat_actor(context, encounter, target_id)
    _preview_attack_action(economy, encounter, actor_id, character)
    return target_id

def _hit(nat: int, total: int, ac: int | None) -> bool | None:
    if nat == RULES.d20_nat_crit:
        return True
    if nat == 1:
        return False
    if ac is None:
        return None
    return total >= ac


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
