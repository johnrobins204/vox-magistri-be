# app/intelligence/tools/encounter.py
"""
`/encounter` tool: select a creature encounter matching level, CR range, region, or edition.

Parsing, normalization, filtering, and rendering are pure and run before any rng call.
Creatures come from context["reference"]["creatures"] (PAT-ARCH-006, PAT-ARCH-011),
with no LLM calls, no file I/O, and no store writes.
"""

from __future__ import annotations

import random
import re
from collections.abc import Mapping
from typing import Any

from app.intelligence.encounter_mapper import build_search
from app.intelligence.encounter_schema import TOOL_SCHEMA as TOOL_SCHEMA
from app.intelligence.encounter_schema import EncounterSpec
from app.intelligence.intent_models import IntentResult
from app.intelligence.tools import ToolError

NAME = "encounter"
DESCRIPTION = "Generate a random monster appropriate for a level and region."

_DEFAULT_RNG = random.Random()

USAGE = (
    "Usage: "
    "/encounter [level=<1-20> | <1-20>] "
    "[region=<region> | <region>] "
    "[edition=2014|2024 | 2014|2024] "
    "[cr_min=<n>] "
    "[cr_max=<n>]"
)
GUIDE_HINT = (
    "Selects a creature from context['reference']['creatures'] using optional filters: "
    "level (1-20, mapped to a default CR range unless overridden), region, edition (2014 or 2024), "
    "and cr_min / cr_max. Accepts either key=value pairs or bare tokens (e.g. /encounter forest 5). "
    "Returns a single rendered encounter and candidate metadata. "
    "No LLM calls, file access, or store mutations occur."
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

_EDITION_ALIASES: dict[str, frozenset[str]] = {
    "2014": frozenset({"2014", "5e"}),
    "2024": frozenset({"2024", "5.5e"}),
}

LEVEL_CR_TABLE: dict[int, tuple[float, float]] = {
    1: (0.0, 1.0),
    2: (0.0, 1.0),
    3: (0.0, 2.0),
    4: (1.0, 3.0),
    5: (2.0, 4.0),
    6: (2.0, 5.0),
    7: (3.0, 6.0),
    8: (4.0, 7.0),
    9: (5.0, 8.0),
    10: (5.0, 10.0),
    11: (6.0, 11.0),
    12: (7.0, 12.0),
    13: (8.0, 13.0),
    14: (9.0, 14.0),
    15: (10.0, 15.0),
    16: (11.0, 16.0),
    17: (12.0, 18.0),
    18: (14.0, 20.0),
    19: (16.0, 22.0),
    20: (18.0, 30.0),
}

_FRACTION_MAP: dict[str, float] = {
    "0": 0.0,
    "1/8": 0.125,
    "1/4": 0.25,
    "1/2": 0.5,
}


def run(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG

    creature = rng.choice(candidates)
    text = _render_creature(creature, spec)

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "monster_id": _get(creature, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def _resolve_spec(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec):
            if (
                intent.cr_min is not None
                and intent.cr_max is not None
                and intent.cr_min > intent.cr_max
            ):
                raise ToolError("cr_min cannot be greater than cr_max.")
            return intent
        if isinstance(intent, IntentResult):
            try:
                return build_search(intent)
            except ValueError as exc:
                raise ToolError(str(exc)) from None
        if isinstance(intent, Mapping):
            try:
                return build_search(intent)
            except ValueError as exc:
                raise ToolError(str(exc)) from None
        raise ToolError(HELP)
    return _parse_args(args)


def _parse_args(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    difficulty: str | None = None
    family: str | None = None
    theme: str | None = None
    role: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", token):
                if level is not None:
                    raise ToolError(HELP)
                level = _parse_level(token)
            elif lowered in REGIONS:
                if region is not None:
                    raise ToolError(HELP)
                region = lowered
            elif token in EDITIONS:
                if edition is not None:
                    raise ToolError(HELP)
                edition = token
            else:
                raise ToolError(HELP)
            continue

        raw_key, raw_value = token.split("=", 1)
        key = raw_key.strip().lower()
        value = raw_value.strip()
        if not key or not value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
        elif key == "difficulty":
            difficulty = value
        elif key == "family":
            family = value
        elif key == "theme":
            theme = value
        elif key == "role":
            role = value
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "cr_max")
        else:
            raise ToolError(f"Unknown parameter '{key}'.")

    if level is not None:
        default_min, default_max = LEVEL_CR_TABLE[level]
        if cr_min is None:
            cr_min = default_min
        if cr_max is None:
            cr_max = default_max

    if cr_min is not None and cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        difficulty=difficulty,
        family=family,
        theme=theme,
        role=role,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def _parse_level(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def _parse_cr_bound(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None or value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def _normalize_region(raw: Any) -> str:
    region = raw.strip().lower()
    if region not in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def _normalize_edition(raw: Any) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError("Edition must be 2014 or 2024.")
    return edition


def _catalog(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def _filter_creatures(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def _match_region(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def _match_edition(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def _render_creature(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = [
        "Random Encounter",
        "",
        f"Monster: {name}",
    ]
    if cr is not None:
        lines.append(f"CR: {cr}")
    if size:
        lines.append(f"Size: {size}")
    if creature_type:
        lines.append(f"Type: {creature_type}")
    if alignment:
        lines.append(f"Alignment: {alignment}")
    if spec.region is not None:
        lines.append(f"Region Filter: {spec.region}")
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def _extract_cr(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def _extract_cr_value(text: str) -> float | None:
    cleaned = text.strip()
    if not cleaned:
        return None
    if cleaned in _FRACTION_MAP:
        return _FRACTION_MAP[cleaned]
    try:
        return float(cleaned)
    except ValueError:
        return None


def _get(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, key, None)


def _flatten(value: Any):
    if isinstance(value, Mapping):
        for v in value.values():
            yield from _flatten(v)
    elif isinstance(value, list | tuple | set):
        for v in value:
            yield from _flatten(v)
    else:
        yield value
