"""Pure copy-first checks, saves, spell and resource resolution."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from app.constants import RULES
from app.intelligence.character_mods import (
    server_ability_modifier,
    server_save_bonus,
    server_skill_bonus,
)
from app.intelligence.tools.roll import evaluate
from app.models.action_economy import NPCProfile, ResolvedActor
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.schemas.action_economy import CastStep, CheckStep, ResourceStep, SaveStep
from app.services.action_economy.action_economy_transitions import ActionEconomyError


def _copy(value: Character | NPCProfile) -> Character | NPCProfile:
    return value.model_copy(deep=True)


def _source(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is not None else npc_profile
    return source


def _resources(source: Character | NPCProfile):
    if isinstance(source, Character):
        return source.economy_profile.resources
    return source.resources


def resolve_participant_actor(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


class ResolutionRng(Protocol):
    """Random-number collaborator for check and save resolution."""

    def randint(self, low: int, high: int) -> int: ...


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


def resolve_check(  # noqa: PLR0913
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= RULES.max_dc:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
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


def resolve_save(  # noqa: PLR0913
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= RULES.max_dc:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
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


def _spell_known(spellcasting: Any, spell_id: str) -> bool:
    return any(spell.spell_slug == spell_id for spell in spellcasting.spells)


def resolve_spell(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > RULES.max_spell_level:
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

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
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
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


@dataclass(frozen=True)
class _ResolutionRequest:
    rng: ResolutionRng | None
    resolve: bool
    simulate_resources: bool
    advantage: bool
    disadvantage: bool
    resource_amount: int


def dispatch_step_resolution(  # noqa: PLR0913
    step: CheckStep | SaveStep | CastStep | ResourceStep,
    character: Character | None,
    npc_profile: NPCProfile | None,
    *,
    rng: ResolutionRng | None,
    resolve: bool,
    simulate_resources: bool,
    advantage: bool,
    disadvantage: bool,
    resource_amount: int,
) -> tuple[dict[str, Any] | None, Character | None, NPCProfile | None]:
    """Resolve one canonical mechanic step and return copied resource state."""
    req = _ResolutionRequest(
        rng=rng,
        resolve=resolve,
        simulate_resources=simulate_resources,
        advantage=advantage,
        disadvantage=disadvantage,
        resource_amount=resource_amount,
    )
    return _dispatch_step_with_request(step, character, npc_profile, req)


def _dispatch_step_with_request(
    step: CheckStep | SaveStep | CastStep | ResourceStep,
    character: Character | None,
    npc_profile: NPCProfile | None,
    req: _ResolutionRequest,
) -> tuple[dict[str, Any] | None, Character | None, NPCProfile | None]:
    result: dict[str, Any]
    if isinstance(step, CastStep):
        result = resolve_spell(step.spell_id, character, npc_profile)
    elif isinstance(step, ResourceStep):
        result = resolve_resource(
            step.resource_id,
            character,
            npc_profile,
            req.resource_amount,
        )
    elif isinstance(step, CheckStep):
        if not req.resolve:
            _validate_unresolved_step(
                "check", character, npc_profile, req.advantage, req.disadvantage
            )
            return None, character, npc_profile
        if req.rng is None:
            raise ActionEconomyError("RNG is required for resolved dice steps")
        result = resolve_check(
            step,
            character,
            npc_profile,
            req.rng,
            advantage=req.advantage,
            disadvantage=req.disadvantage,
        )
    else:
        if not req.resolve:
            _validate_unresolved_step(
                "save", character, npc_profile, req.advantage, req.disadvantage
            )
            return None, character, npc_profile
        if req.rng is None:
            raise ActionEconomyError("RNG is required for resolved dice steps")
        result = resolve_save(
            step,
            character,
            npc_profile,
            req.rng,
            advantage=req.advantage,
            disadvantage=req.disadvantage,
        )

    next_character = result.get("character") or character
    next_npc = result.get("npc_profile") or npc_profile
    if not req.simulate_resources:
        next_character = character
        next_npc = npc_profile
    return result if req.resolve else None, next_character, next_npc


def _validate_unresolved_step(
    label: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    advantage: bool,
    disadvantage: bool,
) -> None:
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    if character is None and npc_profile is None:
        raise ActionEconomyError(f"missing {label} source")


def recharge_resources(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


__all__ = [
    "resolve_check",
    "resolve_save",
    "resolve_spell",
    "resolve_resource",
    "dispatch_step_resolution",
    "resolve_participant_actor",
    "recharge_resources",
]
