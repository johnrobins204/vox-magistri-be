"""Select a random creature from the server-owned typed reference catalog."""

from __future__ import annotations

import random
import re
from collections.abc import Callable, Mapping, Sequence
from typing import Any, Protocol, cast

from app.constants import RULES
from app.intelligence.encounter_mapper import build_search
from app.intelligence.encounter_schema import (
    ENCOUNTER_FIELDS as ENCOUNTER_FIELDS,
)
from app.intelligence.encounter_schema import (
    LEVEL_CR_TABLE as LEVEL_CR_TABLE,
)
from app.intelligence.encounter_schema import TOOL_SCHEMA as TOOL_SCHEMA
from app.intelligence.encounter_schema import EncounterSpec, parse_cr
from app.intelligence.intent_models import IntentResult
from app.intelligence.tools.sdk import ToolContext, ToolError
from app.reference.creatures import Creature

NAME = "encounter"
DESCRIPTION = "Generate a random monster appropriate for a level and region."

USAGE = (
    "Usage: /encounter [level=<1-20> | <1-20>] "
    "[region=<region> | <region>] "
    "[edition=2014|2024 | 2014|2024] "
    "[cr_min=<n>] [cr_max=<n>]"
)
GUIDE_HINT = (
    "Selects a creature from the server reference catalog by level, region, "
    "edition and explicit CR bounds."
)
HELP = f"{USAGE} — pick a matching creature from the reference catalog."

_CATALOG_MISSING = "The creature catalog is empty or unavailable."
_NO_MATCHES = "No creatures match the requested filters."

REGIONS = frozenset(
    {
        "forest",
        "swamp",
        "desert",
        "mountain",
        "arctic",
        "coast",
        "ocean",
        "underground",
        "underdark",
        "urban",
        "plains",
        "grassland",
        "hills",
        "jungle",
        "feywild",
        "shadowfell",
        "wilderness",
    }
)
EDITIONS = frozenset({"2014", "2024"})
_EDITION_ALIASES = {
    "2014": frozenset({"5e", "2014"}),
    "2024": frozenset({"5.5e", "2024"}),
}


class CreatureRng(Protocol):
    def choice(self, candidates: list[Creature]) -> Creature: ...


_DEFAULT_RNG = random.Random()


def run(args: str, context: Any) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    candidates = _filter_creatures(_catalog(context), spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    raw_rng = context.rng if isinstance(context, ToolContext) else context.get("rng")
    rng = cast(CreatureRng, raw_rng or _DEFAULT_RNG)
    creature = rng.choice(candidates)
    return {
        "text": _render_creature(creature, spec),
        "meta": {
            "tool": NAME,
            "monster_id": creature.id,
            "monster_name": creature.name,
            "cr": creature.cr,
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def _resolve_spec(args: str, context: Any) -> EncounterSpec:
    intent = context.intent if isinstance(context, ToolContext) else context.get("intent")
    if intent is None:
        return _parse_args(args)
    if isinstance(intent, EncounterSpec):
        if (
            intent.cr_min is not None
            and intent.cr_max is not None
            and intent.cr_min > intent.cr_max
        ):
            raise ToolError("cr_min cannot be greater than cr_max.")
        return intent
    if isinstance(intent, IntentResult | Mapping):
        try:
            return build_search(intent)
        except ValueError as exc:
            raise ToolError(str(exc)) from None
    raise ToolError(HELP)


def _parse_positional_token(token: str, values: dict[str, object]) -> None:
    lowered = token.lower()
    if re.fullmatch(r"\d+", token):
        if "level" in values:
            raise ToolError(HELP)
        values["level"] = _parse_level(token)
        return
    if lowered in REGIONS:
        if "region" in values:
            raise ToolError(HELP)
        values["region"] = _normalize_region(lowered)
        return
    if token in EDITIONS:
        if "edition" in values:
            raise ToolError(HELP)
        values["edition"] = _normalize_edition(token)
        return
    raise ToolError(HELP)


def _parse_key_value_token(token: str, values: dict[str, object]) -> None:
    raw_key, raw_value = token.split("=", 1)
    key = raw_key.strip().lower()
    value = raw_value.strip()
    if not key or not value:
        raise ToolError(HELP)
    if key not in ENCOUNTER_FIELDS:
        raise ToolError(f"Unknown parameter '{key}'.")
    parsers: dict[str, Callable[[str], object]] = {
        "level": _parse_level,
        "region": _normalize_region,
        "edition": _normalize_edition,
        "difficulty": _normalize_difficulty,
        "family": _normalize_text,
        "theme": _normalize_text,
        "role": _normalize_text,
        "cr_min": lambda raw: _parse_cr_bound(raw, "cr_min"),
        "cr_max": lambda raw: _parse_cr_bound(raw, "cr_max"),
    }
    values[key] = parsers[key](value)


def _parse_args(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    values: dict[str, object] = {}
    for token in args.split():
        if "=" not in token:
            _parse_positional_token(token, values)
        else:
            _parse_key_value_token(token, values)

    try:
        return build_search(values)
    except ValueError as exc:
        raise ToolError(str(exc)) from None


def _catalog(context: Any) -> list[Creature]:
    if isinstance(context, ToolContext):
        services = context.services
    elif isinstance(context, Mapping):
        services = context.get("services")
    else:
        services = None

    if services is not None and services.reference is not None:
        creatures = services.reference.creatures()
    elif isinstance(context, Mapping) and isinstance(context.get("reference"), Mapping):
        creatures = context["reference"].get("creatures")
    else:
        raise ToolError(_CATALOG_MISSING)

    if not isinstance(creatures, Sequence) or not creatures:
        raise ToolError(_CATALOG_MISSING)

    result = list(creatures)

    if not all(isinstance(creature, Creature) for creature in result):
        raise ToolError(_CATALOG_MISSING)

    return result


def _filter_creatures(
    creatures: list[Creature],
    spec: EncounterSpec,
) -> list[Creature]:
    return [
        creature
        for creature in creatures
        if (spec.cr_min is None or creature.cr >= spec.cr_min)
        and (spec.cr_max is None or creature.cr <= spec.cr_max)
        and _match_region(creature, spec.region)
        and _match_edition(creature, spec.edition)
    ]


def _match_region(creature: Creature, region: str | None) -> bool:
    if region is None:
        return True
    return bool(re.search(rf"\b{re.escape(region)}\b", _region_text(creature), re.I))


def _region_text(creature: Creature) -> str:
    entries = (
        *creature.traits,
        *creature.actions,
        *creature.bonus_actions,
        *creature.reactions,
        *creature.legendary_actions,
    )
    return " ".join(
        part for entry in entries for part in (entry.name, entry.desc, entry.usage or "")
    )


def _match_edition(creature: Creature, edition: str | None) -> bool:
    if edition is None:
        return True
    return creature.edition in _EDITION_ALIASES[edition]


def _render_creature(creature: Creature, spec: EncounterSpec) -> str:
    lines = [
        "Random Encounter",
        "",
        f"Monster: {creature.name}",
        f"CR: {creature.cr}",
    ]
    if creature.size:
        lines.append(f"Size: {creature.size}")
    if creature.type:
        lines.append(f"Type: {creature.type}")
    if creature.alignment:
        lines.append(f"Alignment: {creature.alignment}")
    if spec.region is not None:
        lines.append(f"Region Filter: {spec.region}")
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")
    return "\n".join(lines)


def _parse_level(raw: Any) -> int:
    try:
        level = int(raw)
    except (TypeError, ValueError):
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= RULES.max_character_level:
        raise ToolError("Level must be between 1 and 20.")
    return level


def _parse_cr_bound(raw: Any, label: str) -> float:
    try:
        value = parse_cr(raw, label)
    except ValueError as exc:
        raise ToolError(str(exc)) from None
    if value is None:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def _normalize_region(raw: Any) -> str:
    region = str(raw).strip().lower()
    if region not in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def _normalize_edition(raw: Any) -> str:
    edition = str(raw).strip()
    if edition not in EDITIONS:
        raise ToolError("Edition must be 2014 or 2024.")
    return edition


def _normalize_difficulty(raw: Any) -> str:
    difficulty = str(raw).strip().lower()
    if difficulty not in {"easy", "normal", "hard", "deadly"}:
        raise ToolError(f"Unknown difficulty '{difficulty}'.")
    return difficulty


def _normalize_text(raw: Any) -> str:
    return str(raw).strip()
