"""
app/intelligence/tools/encounter.py

Random monster encounter generator.

Examples:

    /encounter
    /encounter 5
    /encounter level=5
    /encounter level=5 region=forest
    /encounter level=8 region=underground edition=2024
    /encounter level=10 cr_min=5 cr_max=12

Uses the in-memory reference catalog:
    context["reference"]["creatures"]

Uses injected RNG when available:
    context["rng"]

Follows:
    - Tool contract required by discover_tool_modules
    - PAT-ARCH-011 style structured lookup
    - No LLM calls
    - No file access
    - No store writes
"""

from __future__ import annotations

from app.intelligence.encounter_schema import TOOL_SCHEMA

from types import SimpleNamespace

import random
import re
from typing import Any

from app.intelligence.tools import ToolError

from app.intelligence.encounter_mapper import (
    build_search,
    EncounterSearch,
)

NAME = "encounter"

DESCRIPTION = "Generate a random monster appropriate for a level and region."

USAGE = (
    "Usage: /encounter level=<1-20> "
    "[region=<region>] "
    "[edition=2014|2024] "
    "[cr_min=<n>] "
    "[cr_max=<n>]"
)
GUIDE_HINT = 'E.g. "Build a medium forest ambush for four level 3 players" -> /encounter medium forest ambush for 4 level 3'

# ------------------------------------------------------------------
# Regions
# ------------------------------------------------------------------

REGIONS = {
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

# ------------------------------------------------------------------
# Encounter difficulty mapping
#
# This is intentionally simple for MVP.
# Can be replaced later with XP-budget logic.
# ------------------------------------------------------------------

LEVEL_CR_TABLE = {
    1: (0, 1),
    2: (0, 1),
    3: (0, 2),
    4: (1, 3),
    5: (2, 4),
    6: (2, 5),
    7: (3, 6),
    8: (4, 7),
    9: (5, 8),
    10: (5, 10),
    11: (6, 11),
    12: (7, 12),
    13: (8, 13),
    14: (9, 14),
    15: (10, 15),
    16: (11, 16),
    17: (12, 18),
    18: (14, 20),
    19: (16, 22),
    20: (18, 30),
}


# ------------------------------------------------------------------
# Public entrypoint
# ------------------------------------------------------------------

def run(args: str, context: dict) -> dict[str, Any]:

    creatures = context.get("reference", {}).get("creatures", [])

    if not creatures:
        raise ToolError("No creature catalog is available.")

    intent = context.get("intent")

    if intent:
        search = build_search(
            SimpleNamespace(**intent)
        )
    else:
        criteria = _parse_args(args)

        search = EncounterSearch(
            cr_min=criteria.cr_main,
            cr_max=criteria.cr_max,
            region=criteria.region,
        )

    candidates = _filter_creatures(
        creatures,
        search,
    )

    if not candidates:
        raise ToolError(
            "No creatures match the requested filters."
        )

    rng = context.get("rng") or random

    creature = rng.choice(candidates)

    text = _render_creature(
        creature,
        search,
    )

    return {
        "text": text,
        "meta": {
            "tool": NAME,
            "monster_id": _get(creature, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": search.region,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


# ------------------------------------------------------------------
# Parsing
# ------------------------------------------------------------------

def _parse_args(args: str) -> dict[str, Any]:
    args = (args or "").strip()

    result = {
        "level": None,
        "region": None,
        "edition": None,
        "cr_min": None,
        "cr_max": None,
    }

    if not args:
        return result

    # shortcut:
    # /encounter 5
    if re.fullmatch(r"\d+", args):
        level = int(args)

        if not 1 <= level <= 20:
            raise ToolError("Level must be between 1 and 20")

        result["level"] = level

        cr_min, cr_max = LEVEL_CR_TABLE[level]
        result["cr_min"] = cr_min
        result["cr_max"] = cr_max

        return result

    for token in args.split():
        if "=" not in token:
            raise ToolError(_USAGE)

        key, value = token.split("=", 1)

        key = key.strip().lower()
        value = value.strip()

        if key == "level":
            try:
                level = int(value)
            except ValueError:
                raise ToolError("Level must be numeric") from None

            if not 1 <= level <= 20:
                raise ToolError("Level must be between 1 and 20")

            result["level"] = level

            cr_min, cr_max = LEVEL_CR_TABLE[level]

            if result["cr_min"] is None:
                result["cr_min"] = cr_min

            if result["cr_max"] is None:
                result["cr_max"] = cr_max

        elif key == "region":
            value = value.lower()

            if value not in REGIONS:
                raise ToolError(
                    f"Unknown region '{value}'."
                )

            result["region"] = value

        elif key == "edition":
            if value not in {"2014", "2024"}:
                raise ToolError(
                    "Edition must be 2014 or 2024"
                )

            result["edition"] = value

        elif key == "cr_min":
            result["cr_min"] = float(value)

        elif key == "cr_max":
            result["cr_max"] = float(value)

        else:
            raise ToolError(
                f"Unknown parameter '{key}'."
            )

    return result


# ------------------------------------------------------------------
# Filtering
# ------------------------------------------------------------------

def _filter_creatures(
    creatures: list[Any],
    criteria: EncounterSearch,
) -> list[Any]:

    matches = []

    for creature in creatures:
        cr = _extract_cr(creature)

        if cr is None:
            continue

        if (
            criteria.cr_min is not None
            and cr < criteria.cr_min
        ):
            continue

        if (
            criteria.cr_max is not None
            and cr > criteria.cr_max
        ):
            continue

        if not _match_region(
            creature,
            criteria.region,
        ):
            continue


        matches.append(creature)

    return matches


def _match_region(
    creature: Any,
    region: str | None,
) -> bool:
    if region is None:
        return True

    searchable = " ".join(
        str(v)
        for v in _flatten(creature)
    ).lower()

    return region in searchable


def _match_edition(
    creature: Any,
    edition: str | None,
) -> bool:
    if edition is None:
        return True

    searchable = " ".join(
        str(v)
        for v in _flatten(creature)
    )

    return edition in searchable


# ------------------------------------------------------------------
# Rendering
# ------------------------------------------------------------------

def _render_creature(
    creature: Any,
    criteria: dict[str, Any],
) -> str:
    name = _get(creature, "name") or "Unknown Creature"

    cr = _extract_cr(creature)

    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = [
        f"Random Encounter",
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

    if criteria.region:
        lines.append(f"Region Filter: {criteria['region']}")

    return "\n".join(lines)


# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------

def _extract_cr(creature: Any) -> float | None:
    candidates = [
        "cr",
        "challenge_rating",
        "challenge",
    ]

    for key in candidates:
        value = _get(creature, key)

        if value is None:
            continue

        if isinstance(value, (int, float)):
            return float(value)

        text = str(value).strip()

        fraction_map = {
            "0": 0.0,
            "1/8": 0.125,
            "1/4": 0.25,
            "1/2": 0.5,
        }

        if text in fraction_map:
            return fraction_map[text]

        try:
            return float(text)
        except ValueError:
            pass

    return None


def _get(obj: Any, key: str) -> Any:
    if isinstance(obj, dict):
        return obj.get(key)

    return getattr(obj, key, None)


def _flatten(value: Any):
    if isinstance(value, dict):
        for v in value.values():
            yield from _flatten(v)

    elif isinstance(value, (list, tuple, set)):
        for v in value:
            yield from _flatten(v)

    else:
        yield value