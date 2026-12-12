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
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

from app.intelligence.encounter_mapper import EncounterSearch, build_search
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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass(frozen=True)
class EncounterSpec:
    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None
mutants_x_run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run__mutmut)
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


def x_run__mutmut_orig(args: str, context: dict) -> dict[str, Any]:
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


def x_run__mutmut_1(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = None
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


def x_run__mutmut_2(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args and "").strip()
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


def x_run__mutmut_3(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "XXXX").strip()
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


def x_run__mutmut_4(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.upper() == "help":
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


def x_run__mutmut_5(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() != "help":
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


def x_run__mutmut_6(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "XXhelpXX":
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


def x_run__mutmut_7(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "HELP":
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


def x_run__mutmut_8(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"XXtextXX": HELP, "meta": {"tool": NAME, "help": True}}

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


def x_run__mutmut_9(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"TEXT": HELP, "meta": {"tool": NAME, "help": True}}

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


def x_run__mutmut_10(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "XXmetaXX": {"tool": NAME, "help": True}}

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


def x_run__mutmut_11(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "META": {"tool": NAME, "help": True}}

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


def x_run__mutmut_12(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"XXtoolXX": NAME, "help": True}}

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


def x_run__mutmut_13(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"TOOL": NAME, "help": True}}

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


def x_run__mutmut_14(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "XXhelpXX": True}}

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


def x_run__mutmut_15(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "HELP": True}}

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


def x_run__mutmut_16(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": False}}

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


def x_run__mutmut_17(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = None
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


def x_run__mutmut_18(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(None, context)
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


def x_run__mutmut_19(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, None)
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


def x_run__mutmut_20(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(context)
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


def x_run__mutmut_21(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, )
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


def x_run__mutmut_22(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = None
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


def x_run__mutmut_23(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(None)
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


def x_run__mutmut_24(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = None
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


def x_run__mutmut_25(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(None, spec)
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


def x_run__mutmut_26(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, None)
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


def x_run__mutmut_27(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(spec)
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


def x_run__mutmut_28(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, )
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


def x_run__mutmut_29(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if candidates:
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


def x_run__mutmut_30(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(None)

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


def x_run__mutmut_31(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    rng = None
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


def x_run__mutmut_32(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    rng = context.get(None)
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


def x_run__mutmut_33(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    rng = context.get("XXrngXX")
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


def x_run__mutmut_34(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    rng = context.get("RNG")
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


def x_run__mutmut_35(args: str, context: dict) -> dict[str, Any]:
    cleaned_args = (args or "").strip()
    if cleaned_args.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    spec = _resolve_spec(cleaned_args, context)
    creatures = _catalog(context)
    candidates = _filter_creatures(creatures, spec)
    if not candidates:
        raise ToolError(_NO_MATCHES)

    rng = context.get("rng")
    if rng is not None:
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


def x_run__mutmut_36(args: str, context: dict) -> dict[str, Any]:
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
        rng = None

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


def x_run__mutmut_37(args: str, context: dict) -> dict[str, Any]:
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

    creature = None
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


def x_run__mutmut_38(args: str, context: dict) -> dict[str, Any]:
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

    creature = rng.choice(None)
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


def x_run__mutmut_39(args: str, context: dict) -> dict[str, Any]:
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
    text = None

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


def x_run__mutmut_40(args: str, context: dict) -> dict[str, Any]:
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
    text = _render_creature(None, spec)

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


def x_run__mutmut_41(args: str, context: dict) -> dict[str, Any]:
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
    text = _render_creature(creature, None)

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


def x_run__mutmut_42(args: str, context: dict) -> dict[str, Any]:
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
    text = _render_creature(spec)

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


def x_run__mutmut_43(args: str, context: dict) -> dict[str, Any]:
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
    text = _render_creature(creature, )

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


def x_run__mutmut_44(args: str, context: dict) -> dict[str, Any]:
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
        "XXtextXX": text,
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


def x_run__mutmut_45(args: str, context: dict) -> dict[str, Any]:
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
        "TEXT": text,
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


def x_run__mutmut_46(args: str, context: dict) -> dict[str, Any]:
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
        "XXmetaXX": {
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


def x_run__mutmut_47(args: str, context: dict) -> dict[str, Any]:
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
        "META": {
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


def x_run__mutmut_48(args: str, context: dict) -> dict[str, Any]:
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
            "XXtoolXX": NAME,
            "monster_id": _get(creature, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_49(args: str, context: dict) -> dict[str, Any]:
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
            "TOOL": NAME,
            "monster_id": _get(creature, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_50(args: str, context: dict) -> dict[str, Any]:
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
            "XXmonster_idXX": _get(creature, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_51(args: str, context: dict) -> dict[str, Any]:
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
            "MONSTER_ID": _get(creature, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_52(args: str, context: dict) -> dict[str, Any]:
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
            "monster_id": _get(None, "id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_53(args: str, context: dict) -> dict[str, Any]:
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
            "monster_id": _get(creature, None),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_54(args: str, context: dict) -> dict[str, Any]:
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
            "monster_id": _get("id"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_55(args: str, context: dict) -> dict[str, Any]:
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
            "monster_id": _get(creature, ),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_56(args: str, context: dict) -> dict[str, Any]:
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
            "monster_id": _get(creature, "XXidXX"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_57(args: str, context: dict) -> dict[str, Any]:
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
            "monster_id": _get(creature, "ID"),
            "monster_name": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_58(args: str, context: dict) -> dict[str, Any]:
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
            "XXmonster_nameXX": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_59(args: str, context: dict) -> dict[str, Any]:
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
            "MONSTER_NAME": _get(creature, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_60(args: str, context: dict) -> dict[str, Any]:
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
            "monster_name": _get(None, "name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_61(args: str, context: dict) -> dict[str, Any]:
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
            "monster_name": _get(creature, None),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_62(args: str, context: dict) -> dict[str, Any]:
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
            "monster_name": _get("name"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_63(args: str, context: dict) -> dict[str, Any]:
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
            "monster_name": _get(creature, ),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_64(args: str, context: dict) -> dict[str, Any]:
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
            "monster_name": _get(creature, "XXnameXX"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_65(args: str, context: dict) -> dict[str, Any]:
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
            "monster_name": _get(creature, "NAME"),
            "cr": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_66(args: str, context: dict) -> dict[str, Any]:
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
            "XXcrXX": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_67(args: str, context: dict) -> dict[str, Any]:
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
            "CR": _extract_cr(creature),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_68(args: str, context: dict) -> dict[str, Any]:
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
            "cr": _extract_cr(None),
            "region": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_69(args: str, context: dict) -> dict[str, Any]:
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
            "XXregionXX": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_70(args: str, context: dict) -> dict[str, Any]:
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
            "REGION": spec.region,
            "edition": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_71(args: str, context: dict) -> dict[str, Any]:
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
            "XXeditionXX": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_72(args: str, context: dict) -> dict[str, Any]:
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
            "EDITION": spec.edition,
            "candidate_count": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_73(args: str, context: dict) -> dict[str, Any]:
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
            "XXcandidate_countXX": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_74(args: str, context: dict) -> dict[str, Any]:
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
            "CANDIDATE_COUNT": len(candidates),
            "selection_method": "random_filtered",
        },
    }


def x_run__mutmut_75(args: str, context: dict) -> dict[str, Any]:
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
            "XXselection_methodXX": "random_filtered",
        },
    }


def x_run__mutmut_76(args: str, context: dict) -> dict[str, Any]:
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
            "SELECTION_METHOD": "random_filtered",
        },
    }


def x_run__mutmut_77(args: str, context: dict) -> dict[str, Any]:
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
            "selection_method": "XXrandom_filteredXX",
        },
    }


def x_run__mutmut_78(args: str, context: dict) -> dict[str, Any]:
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
            "selection_method": "RANDOM_FILTERED",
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
mutants_x__resolve_spec__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__resolve_spec__mutmut)
def _resolve_spec(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_orig(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_1(args: str, context: dict) -> EncounterSpec:
    intent = None
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_2(args: str, context: dict) -> EncounterSpec:
    intent = context.get(None)
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_3(args: str, context: dict) -> EncounterSpec:
    intent = context.get("XXintentXX")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_4(args: str, context: dict) -> EncounterSpec:
    intent = context.get("INTENT")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_5(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_6(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(None)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_7(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = None
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_8(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(None)
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_9(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(None)
        raise ToolError(HELP)
    return _parse_args(args)


def x__resolve_spec__mutmut_10(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(None)
    return _parse_args(args)


def x__resolve_spec__mutmut_11(args: str, context: dict) -> EncounterSpec:
    intent = context.get("intent")
    if intent is not None:
        if isinstance(intent, EncounterSpec | EncounterSearch):
            return _spec_from_mapped(intent)
        if isinstance(intent, Mapping):
            mapped = build_search(SimpleNamespace(**intent))
            return _spec_from_mapped(mapped)
        raise ToolError(HELP)
    return _parse_args(None)

mutants_x__resolve_spec__mutmut['_mutmut_orig'] = x__resolve_spec__mutmut_orig # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_1'] = x__resolve_spec__mutmut_1 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_2'] = x__resolve_spec__mutmut_2 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_3'] = x__resolve_spec__mutmut_3 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_4'] = x__resolve_spec__mutmut_4 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_5'] = x__resolve_spec__mutmut_5 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_6'] = x__resolve_spec__mutmut_6 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_7'] = x__resolve_spec__mutmut_7 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_8'] = x__resolve_spec__mutmut_8 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_9'] = x__resolve_spec__mutmut_9 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_10'] = x__resolve_spec__mutmut_10 # type: ignore # mutmut generated
mutants_x__resolve_spec__mutmut['x__resolve_spec__mutmut_11'] = x__resolve_spec__mutmut_11 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__spec_from_mapped__mutmut)
def _spec_from_mapped(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_orig(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_1(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = None
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_2(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(None, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_3(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, None)
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_4(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get("region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_5(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, )
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_6(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "XXregionXX")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_7(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "REGION")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_8(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = None
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_9(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(None, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_10(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, None)
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_11(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get("edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_12(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, )
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_13(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "XXeditionXX")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_14(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "EDITION")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_15(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = None
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_16(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(None, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_17(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, None)
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_18(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get("level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_19(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, )
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_20(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "XXlevelXX")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_21(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "LEVEL")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_22(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_23(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if (raw_level is not None) and False else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_24(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if (raw_level is not None) or True else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_25(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(None) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_26(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(None)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_27(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_28(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = None
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_29(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(None)
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_30(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(None, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_31(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, None))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_32(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get("cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_33(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, ))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_34(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "XXcr_minXX"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_35(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "CR_MIN"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_36(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = None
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_37(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(None)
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_38(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(None, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_39(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, None))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_40(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get("cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_41(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, ))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_42(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "XXcr_maxXX"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_43(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "CR_MAX"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_44(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_45(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = None
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_46(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is not None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_47(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = None
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_48(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is not None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_49(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = None
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_50(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None or cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_51(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None or cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_52(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_53(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_54(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min >= cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_55(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError(None)
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_56(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("XXcr_min cannot be greater than cr_max.XX")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_57(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("CR_MIN CANNOT BE GREATER THAN CR_MAX.")
        return EncounterSpec(
            level=level,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_58(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            level=None,
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_59(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_60(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_61(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=None,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_62(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=None,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_63(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
        if level is not None:
            default_min, default_max = LEVEL_CR_TABLE[level]
            if cr_min is None:
                cr_min = default_min
            if cr_max is None:
                cr_max = default_max
        if cr_min is not None and cr_max is not None and cr_min > cr_max:
            raise ToolError("cr_min cannot be greater than cr_max.")
        return EncounterSpec(
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_64(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_65(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_66(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_67(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_68(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if (raw_region) and False else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_69(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if (raw_region) or True else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_70(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(None) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_71(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(None)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_72(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if (raw_edition) and False else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_73(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if (raw_edition) or True else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_74(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(None) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_75(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(None)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(HELP)


def x__spec_from_mapped__mutmut_76(mapped: Any) -> EncounterSpec:
    if isinstance(mapped, EncounterSpec):
        return mapped
    if isinstance(mapped, EncounterSearch | Mapping):
        raw_region = _get(mapped, "region")
        raw_edition = _get(mapped, "edition")
        raw_level = _get(mapped, "level")
        level = _parse_level(str(raw_level)) if raw_level is not None else None
        cr_min = _to_float_or_none(_get(mapped, "cr_min"))
        cr_max = _to_float_or_none(_get(mapped, "cr_max"))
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
            region=_normalize_region(str(raw_region)) if raw_region else None,
            edition=_normalize_edition(str(raw_edition)) if raw_edition else None,
            cr_min=cr_min,
            cr_max=cr_max,
        )
    raise ToolError(None)

mutants_x__spec_from_mapped__mutmut['_mutmut_orig'] = x__spec_from_mapped__mutmut_orig # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_1'] = x__spec_from_mapped__mutmut_1 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_2'] = x__spec_from_mapped__mutmut_2 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_3'] = x__spec_from_mapped__mutmut_3 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_4'] = x__spec_from_mapped__mutmut_4 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_5'] = x__spec_from_mapped__mutmut_5 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_6'] = x__spec_from_mapped__mutmut_6 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_7'] = x__spec_from_mapped__mutmut_7 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_8'] = x__spec_from_mapped__mutmut_8 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_9'] = x__spec_from_mapped__mutmut_9 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_10'] = x__spec_from_mapped__mutmut_10 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_11'] = x__spec_from_mapped__mutmut_11 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_12'] = x__spec_from_mapped__mutmut_12 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_13'] = x__spec_from_mapped__mutmut_13 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_14'] = x__spec_from_mapped__mutmut_14 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_15'] = x__spec_from_mapped__mutmut_15 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_16'] = x__spec_from_mapped__mutmut_16 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_17'] = x__spec_from_mapped__mutmut_17 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_18'] = x__spec_from_mapped__mutmut_18 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_19'] = x__spec_from_mapped__mutmut_19 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_20'] = x__spec_from_mapped__mutmut_20 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_21'] = x__spec_from_mapped__mutmut_21 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_22'] = x__spec_from_mapped__mutmut_22 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_23'] = x__spec_from_mapped__mutmut_23 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_24'] = x__spec_from_mapped__mutmut_24 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_25'] = x__spec_from_mapped__mutmut_25 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_26'] = x__spec_from_mapped__mutmut_26 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_27'] = x__spec_from_mapped__mutmut_27 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_28'] = x__spec_from_mapped__mutmut_28 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_29'] = x__spec_from_mapped__mutmut_29 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_30'] = x__spec_from_mapped__mutmut_30 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_31'] = x__spec_from_mapped__mutmut_31 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_32'] = x__spec_from_mapped__mutmut_32 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_33'] = x__spec_from_mapped__mutmut_33 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_34'] = x__spec_from_mapped__mutmut_34 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_35'] = x__spec_from_mapped__mutmut_35 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_36'] = x__spec_from_mapped__mutmut_36 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_37'] = x__spec_from_mapped__mutmut_37 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_38'] = x__spec_from_mapped__mutmut_38 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_39'] = x__spec_from_mapped__mutmut_39 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_40'] = x__spec_from_mapped__mutmut_40 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_41'] = x__spec_from_mapped__mutmut_41 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_42'] = x__spec_from_mapped__mutmut_42 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_43'] = x__spec_from_mapped__mutmut_43 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_44'] = x__spec_from_mapped__mutmut_44 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_45'] = x__spec_from_mapped__mutmut_45 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_46'] = x__spec_from_mapped__mutmut_46 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_47'] = x__spec_from_mapped__mutmut_47 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_48'] = x__spec_from_mapped__mutmut_48 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_49'] = x__spec_from_mapped__mutmut_49 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_50'] = x__spec_from_mapped__mutmut_50 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_51'] = x__spec_from_mapped__mutmut_51 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_52'] = x__spec_from_mapped__mutmut_52 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_53'] = x__spec_from_mapped__mutmut_53 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_54'] = x__spec_from_mapped__mutmut_54 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_55'] = x__spec_from_mapped__mutmut_55 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_56'] = x__spec_from_mapped__mutmut_56 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_57'] = x__spec_from_mapped__mutmut_57 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_58'] = x__spec_from_mapped__mutmut_58 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_59'] = x__spec_from_mapped__mutmut_59 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_60'] = x__spec_from_mapped__mutmut_60 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_61'] = x__spec_from_mapped__mutmut_61 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_62'] = x__spec_from_mapped__mutmut_62 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_63'] = x__spec_from_mapped__mutmut_63 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_64'] = x__spec_from_mapped__mutmut_64 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_65'] = x__spec_from_mapped__mutmut_65 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_66'] = x__spec_from_mapped__mutmut_66 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_67'] = x__spec_from_mapped__mutmut_67 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_68'] = x__spec_from_mapped__mutmut_68 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_69'] = x__spec_from_mapped__mutmut_69 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_70'] = x__spec_from_mapped__mutmut_70 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_71'] = x__spec_from_mapped__mutmut_71 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_72'] = x__spec_from_mapped__mutmut_72 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_73'] = x__spec_from_mapped__mutmut_73 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_74'] = x__spec_from_mapped__mutmut_74 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_75'] = x__spec_from_mapped__mutmut_75 # type: ignore # mutmut generated
mutants_x__spec_from_mapped__mutmut['x__spec_from_mapped__mutmut_76'] = x__spec_from_mapped__mutmut_76 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_args__mutmut)
def _parse_args(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_orig(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_1(args: str) -> EncounterSpec:
    if args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_2(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = ""
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_3(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = ""
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_4(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = ""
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_5(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = ""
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_6(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = ""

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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_7(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "XX=XX" not in token:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_8(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" in token:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_9(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_10(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.upper()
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_11(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(None, token):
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_12(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", None):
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_13(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(token):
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_14(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", ):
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_15(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"XX\d+XX", token):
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_16(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", token):
                if level is None:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_17(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", token):
                if level is not None:
                    raise ToolError(None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_18(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", token):
                if level is not None:
                    raise ToolError(HELP)
                level = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_19(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", token):
                if level is not None:
                    raise ToolError(HELP)
                level = _parse_level(None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_20(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    for token in args.split():
        if "=" not in token:
            lowered = token.lower()
            if re.fullmatch(r"\d+", token):
                if level is not None:
                    raise ToolError(HELP)
                level = _parse_level(token)
            elif lowered not in REGIONS:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_21(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                if region is None:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_22(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                    raise ToolError(None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_23(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                region = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_24(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            elif token not in EDITIONS:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_25(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                if edition is None:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_26(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                    raise ToolError(None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_27(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                edition = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_28(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
                raise ToolError(None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_29(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            break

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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_30(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_31(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.split(None, 1)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_32(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.split("=", None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_33(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.split(1)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_34(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.split("=", )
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_35(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.rsplit("=", 1)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_36(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.split("XX=XX", 1)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_37(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        raw_key, raw_value = token.split("=", 2)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_38(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        key = None
        value = raw_value.strip()
        if not key or not value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_39(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        key = raw_key.strip().upper()
        value = raw_value.strip()
        if not key or not value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_40(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        value = None
        if not key or not value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_41(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        if not key and not value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_42(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        if key or not value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_43(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        if not key or value:
            raise ToolError(HELP)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_44(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            raise ToolError(None)

        if key == "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_45(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        if key != "level":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_46(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        if key == "XXlevelXX":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_47(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

        if key == "LEVEL":
            level = _parse_level(value)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_48(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            level = None
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_49(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            level = _parse_level(None)
        elif key == "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_50(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key != "region":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_51(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "XXregionXX":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_52(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "REGION":
            region = _normalize_region(value)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_53(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            region = None
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_54(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            region = _normalize_region(None)
        elif key == "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_55(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key != "edition":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_56(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "XXeditionXX":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_57(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "EDITION":
            edition = _normalize_edition(value)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_58(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            edition = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_59(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            edition = _normalize_edition(None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_60(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key != "cr_min":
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_61(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "XXcr_minXX":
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_62(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "CR_MIN":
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_63(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_64(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(None, "cr_min")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_65(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_66(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound("cr_min")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_67(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, )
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_68(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "XXcr_minXX")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_69(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "CR_MIN")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_70(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key != "cr_max":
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_71(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "XXcr_maxXX":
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_72(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "CR_MAX":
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_73(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_74(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(None, "cr_max")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_75(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, None)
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_76(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound("cr_max")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_77(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, )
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_78(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "XXcr_maxXX")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_79(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "CR_MAX")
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_80(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "cr_max")
        else:
            raise ToolError(None)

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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_81(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "cr_max")
        else:
            raise ToolError(f"Unknown parameter '{key}'.")

    if level is None:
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_82(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "cr_max")
        else:
            raise ToolError(f"Unknown parameter '{key}'.")

    if level is not None:
        default_min, default_max = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_83(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "cr_max")
        else:
            raise ToolError(f"Unknown parameter '{key}'.")

    if level is not None:
        default_min, default_max = LEVEL_CR_TABLE[level]
        if cr_min is not None:
            cr_min = default_min
        if cr_max is None:
            cr_max = default_max

    if cr_min is not None and cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_84(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        elif key == "cr_min":
            cr_min = _parse_cr_bound(value, "cr_min")
        elif key == "cr_max":
            cr_max = _parse_cr_bound(value, "cr_max")
        else:
            raise ToolError(f"Unknown parameter '{key}'.")

    if level is not None:
        default_min, default_max = LEVEL_CR_TABLE[level]
        if cr_min is None:
            cr_min = None
        if cr_max is None:
            cr_max = default_max

    if cr_min is not None and cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_85(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        if cr_max is not None:
            cr_max = default_max

    if cr_min is not None and cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_86(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
            cr_max = None

    if cr_min is not None and cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_87(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

    if cr_min is not None and cr_max is not None or cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_88(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

    if cr_min is not None or cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_89(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

    if cr_min is None and cr_max is not None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_90(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

    if cr_min is not None and cr_max is None and cr_min > cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_91(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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

    if cr_min is not None and cr_max is not None and cr_min >= cr_max:
        raise ToolError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_92(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        raise ToolError(None)

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_93(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        raise ToolError("XXcr_min cannot be greater than cr_max.XX")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_94(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        raise ToolError("CR_MIN CANNOT BE GREATER THAN CR_MAX.")

    return EncounterSpec(
        level=level,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_95(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        level=None,
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_96(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        region=None,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_97(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        edition=None,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_98(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=None,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_99(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=None,
    )


def x__parse_args__mutmut_100(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        region=region,
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_101(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        edition=edition,
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_102(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        cr_max=cr_max,
    )


def x__parse_args__mutmut_103(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_max=cr_max,
    )


def x__parse_args__mutmut_104(args: str) -> EncounterSpec:
    if not args:
        return EncounterSpec()

    level: int | None = None
    region: str | None = None
    edition: str | None = None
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
        cr_min=cr_min,
        )

mutants_x__parse_args__mutmut['_mutmut_orig'] = x__parse_args__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_1'] = x__parse_args__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_2'] = x__parse_args__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_3'] = x__parse_args__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_4'] = x__parse_args__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_5'] = x__parse_args__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_6'] = x__parse_args__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_7'] = x__parse_args__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_8'] = x__parse_args__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_9'] = x__parse_args__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_10'] = x__parse_args__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_11'] = x__parse_args__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_12'] = x__parse_args__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_13'] = x__parse_args__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_14'] = x__parse_args__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_15'] = x__parse_args__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_16'] = x__parse_args__mutmut_16 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_17'] = x__parse_args__mutmut_17 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_18'] = x__parse_args__mutmut_18 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_19'] = x__parse_args__mutmut_19 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_20'] = x__parse_args__mutmut_20 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_21'] = x__parse_args__mutmut_21 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_22'] = x__parse_args__mutmut_22 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_23'] = x__parse_args__mutmut_23 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_24'] = x__parse_args__mutmut_24 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_25'] = x__parse_args__mutmut_25 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_26'] = x__parse_args__mutmut_26 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_27'] = x__parse_args__mutmut_27 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_28'] = x__parse_args__mutmut_28 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_29'] = x__parse_args__mutmut_29 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_30'] = x__parse_args__mutmut_30 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_31'] = x__parse_args__mutmut_31 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_32'] = x__parse_args__mutmut_32 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_33'] = x__parse_args__mutmut_33 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_34'] = x__parse_args__mutmut_34 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_35'] = x__parse_args__mutmut_35 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_36'] = x__parse_args__mutmut_36 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_37'] = x__parse_args__mutmut_37 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_38'] = x__parse_args__mutmut_38 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_39'] = x__parse_args__mutmut_39 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_40'] = x__parse_args__mutmut_40 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_41'] = x__parse_args__mutmut_41 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_42'] = x__parse_args__mutmut_42 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_43'] = x__parse_args__mutmut_43 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_44'] = x__parse_args__mutmut_44 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_45'] = x__parse_args__mutmut_45 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_46'] = x__parse_args__mutmut_46 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_47'] = x__parse_args__mutmut_47 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_48'] = x__parse_args__mutmut_48 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_49'] = x__parse_args__mutmut_49 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_50'] = x__parse_args__mutmut_50 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_51'] = x__parse_args__mutmut_51 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_52'] = x__parse_args__mutmut_52 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_53'] = x__parse_args__mutmut_53 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_54'] = x__parse_args__mutmut_54 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_55'] = x__parse_args__mutmut_55 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_56'] = x__parse_args__mutmut_56 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_57'] = x__parse_args__mutmut_57 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_58'] = x__parse_args__mutmut_58 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_59'] = x__parse_args__mutmut_59 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_60'] = x__parse_args__mutmut_60 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_61'] = x__parse_args__mutmut_61 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_62'] = x__parse_args__mutmut_62 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_63'] = x__parse_args__mutmut_63 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_64'] = x__parse_args__mutmut_64 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_65'] = x__parse_args__mutmut_65 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_66'] = x__parse_args__mutmut_66 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_67'] = x__parse_args__mutmut_67 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_68'] = x__parse_args__mutmut_68 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_69'] = x__parse_args__mutmut_69 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_70'] = x__parse_args__mutmut_70 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_71'] = x__parse_args__mutmut_71 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_72'] = x__parse_args__mutmut_72 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_73'] = x__parse_args__mutmut_73 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_74'] = x__parse_args__mutmut_74 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_75'] = x__parse_args__mutmut_75 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_76'] = x__parse_args__mutmut_76 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_77'] = x__parse_args__mutmut_77 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_78'] = x__parse_args__mutmut_78 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_79'] = x__parse_args__mutmut_79 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_80'] = x__parse_args__mutmut_80 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_81'] = x__parse_args__mutmut_81 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_82'] = x__parse_args__mutmut_82 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_83'] = x__parse_args__mutmut_83 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_84'] = x__parse_args__mutmut_84 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_85'] = x__parse_args__mutmut_85 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_86'] = x__parse_args__mutmut_86 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_87'] = x__parse_args__mutmut_87 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_88'] = x__parse_args__mutmut_88 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_89'] = x__parse_args__mutmut_89 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_90'] = x__parse_args__mutmut_90 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_91'] = x__parse_args__mutmut_91 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_92'] = x__parse_args__mutmut_92 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_93'] = x__parse_args__mutmut_93 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_94'] = x__parse_args__mutmut_94 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_95'] = x__parse_args__mutmut_95 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_96'] = x__parse_args__mutmut_96 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_97'] = x__parse_args__mutmut_97 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_98'] = x__parse_args__mutmut_98 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_99'] = x__parse_args__mutmut_99 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_100'] = x__parse_args__mutmut_100 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_101'] = x__parse_args__mutmut_101 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_102'] = x__parse_args__mutmut_102 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_103'] = x__parse_args__mutmut_103 # type: ignore # mutmut generated
mutants_x__parse_args__mutmut['x__parse_args__mutmut_104'] = x__parse_args__mutmut_104 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_level__mutmut)
def _parse_level(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_orig(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_1(raw: str) -> int:
    try:
        level = None
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_2(raw: str) -> int:
    try:
        level = int(None)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_3(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError(None) from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_4(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("XXLevel must be numeric.XX") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_5(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_6(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("LEVEL MUST BE NUMERIC.") from None
    if not 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_7(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if 1 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_8(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 2 <= level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_9(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 < level <= 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_10(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level < 20:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_11(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 21:
        raise ToolError("Level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_12(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError(None)
    return level


def x__parse_level__mutmut_13(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("XXLevel must be between 1 and 20.XX")
    return level


def x__parse_level__mutmut_14(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("level must be between 1 and 20.")
    return level


def x__parse_level__mutmut_15(raw: str) -> int:
    try:
        level = int(raw)
    except ValueError:
        raise ToolError("Level must be numeric.") from None
    if not 1 <= level <= 20:
        raise ToolError("LEVEL MUST BE BETWEEN 1 AND 20.")
    return level

mutants_x__parse_level__mutmut['_mutmut_orig'] = x__parse_level__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_1'] = x__parse_level__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_2'] = x__parse_level__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_3'] = x__parse_level__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_4'] = x__parse_level__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_5'] = x__parse_level__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_6'] = x__parse_level__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_7'] = x__parse_level__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_8'] = x__parse_level__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_9'] = x__parse_level__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_10'] = x__parse_level__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_11'] = x__parse_level__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_12'] = x__parse_level__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_13'] = x__parse_level__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_14'] = x__parse_level__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_level__mutmut['x__parse_level__mutmut_15'] = x__parse_level__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_cr_bound__mutmut)
def _parse_cr_bound(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None or value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_orig(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None or value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_1(raw: str, label: str) -> float:
    value = None
    if value is None or value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_2(raw: str, label: str) -> float:
    value = _extract_cr_value(None)
    if value is None or value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_3(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None and value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_4(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is not None or value < 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_5(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None or value <= 0:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_6(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None or value < 1:
        raise ToolError(f"{label} must be a non-negative number.")
    return value


def x__parse_cr_bound__mutmut_7(raw: str, label: str) -> float:
    value = _extract_cr_value(raw)
    if value is None or value < 0:
        raise ToolError(None)
    return value

mutants_x__parse_cr_bound__mutmut['_mutmut_orig'] = x__parse_cr_bound__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_1'] = x__parse_cr_bound__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_2'] = x__parse_cr_bound__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_3'] = x__parse_cr_bound__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_4'] = x__parse_cr_bound__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_5'] = x__parse_cr_bound__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_6'] = x__parse_cr_bound__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_cr_bound__mutmut['x__parse_cr_bound__mutmut_7'] = x__parse_cr_bound__mutmut_7 # type: ignore # mutmut generated
mutants_x__normalize_region__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__normalize_region__mutmut)
def _normalize_region(raw: str) -> str:
    region = raw.strip().lower()
    if region not in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def x__normalize_region__mutmut_orig(raw: str) -> str:
    region = raw.strip().lower()
    if region not in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def x__normalize_region__mutmut_1(raw: str) -> str:
    region = None
    if region not in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def x__normalize_region__mutmut_2(raw: str) -> str:
    region = raw.strip().upper()
    if region not in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def x__normalize_region__mutmut_3(raw: str) -> str:
    region = raw.strip().lower()
    if region in REGIONS:
        raise ToolError(f"Unknown region '{region}'.")
    return region


def x__normalize_region__mutmut_4(raw: str) -> str:
    region = raw.strip().lower()
    if region not in REGIONS:
        raise ToolError(None)
    return region

mutants_x__normalize_region__mutmut['_mutmut_orig'] = x__normalize_region__mutmut_orig # type: ignore # mutmut generated
mutants_x__normalize_region__mutmut['x__normalize_region__mutmut_1'] = x__normalize_region__mutmut_1 # type: ignore # mutmut generated
mutants_x__normalize_region__mutmut['x__normalize_region__mutmut_2'] = x__normalize_region__mutmut_2 # type: ignore # mutmut generated
mutants_x__normalize_region__mutmut['x__normalize_region__mutmut_3'] = x__normalize_region__mutmut_3 # type: ignore # mutmut generated
mutants_x__normalize_region__mutmut['x__normalize_region__mutmut_4'] = x__normalize_region__mutmut_4 # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__normalize_edition__mutmut)
def _normalize_edition(raw: str) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError("Edition must be 2014 or 2024.")
    return edition


def x__normalize_edition__mutmut_orig(raw: str) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError("Edition must be 2014 or 2024.")
    return edition


def x__normalize_edition__mutmut_1(raw: str) -> str:
    edition = None
    if edition not in EDITIONS:
        raise ToolError("Edition must be 2014 or 2024.")
    return edition


def x__normalize_edition__mutmut_2(raw: str) -> str:
    edition = raw.strip()
    if edition in EDITIONS:
        raise ToolError("Edition must be 2014 or 2024.")
    return edition


def x__normalize_edition__mutmut_3(raw: str) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError(None)
    return edition


def x__normalize_edition__mutmut_4(raw: str) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError("XXEdition must be 2014 or 2024.XX")
    return edition


def x__normalize_edition__mutmut_5(raw: str) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError("edition must be 2014 or 2024.")
    return edition


def x__normalize_edition__mutmut_6(raw: str) -> str:
    edition = raw.strip()
    if edition not in EDITIONS:
        raise ToolError("EDITION MUST BE 2014 OR 2024.")
    return edition

mutants_x__normalize_edition__mutmut['_mutmut_orig'] = x__normalize_edition__mutmut_orig # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut['x__normalize_edition__mutmut_1'] = x__normalize_edition__mutmut_1 # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut['x__normalize_edition__mutmut_2'] = x__normalize_edition__mutmut_2 # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut['x__normalize_edition__mutmut_3'] = x__normalize_edition__mutmut_3 # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut['x__normalize_edition__mutmut_4'] = x__normalize_edition__mutmut_4 # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut['x__normalize_edition__mutmut_5'] = x__normalize_edition__mutmut_5 # type: ignore # mutmut generated
mutants_x__normalize_edition__mutmut['x__normalize_edition__mutmut_6'] = x__normalize_edition__mutmut_6 # type: ignore # mutmut generated
mutants_x__to_float_or_none__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__to_float_or_none__mutmut)
def _to_float_or_none(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, int | float):
        return float(value)
    return _extract_cr_value(str(value))


def x__to_float_or_none__mutmut_orig(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, int | float):
        return float(value)
    return _extract_cr_value(str(value))


def x__to_float_or_none__mutmut_1(value: Any) -> float | None:
    if value is not None:
        return None
    if isinstance(value, int | float):
        return float(value)
    return _extract_cr_value(str(value))


def x__to_float_or_none__mutmut_2(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, int | float):
        return float(None)
    return _extract_cr_value(str(value))


def x__to_float_or_none__mutmut_3(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, int | float):
        return float(value)
    return _extract_cr_value(None)


def x__to_float_or_none__mutmut_4(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, int | float):
        return float(value)
    return _extract_cr_value(str(None))

mutants_x__to_float_or_none__mutmut['_mutmut_orig'] = x__to_float_or_none__mutmut_orig # type: ignore # mutmut generated
mutants_x__to_float_or_none__mutmut['x__to_float_or_none__mutmut_1'] = x__to_float_or_none__mutmut_1 # type: ignore # mutmut generated
mutants_x__to_float_or_none__mutmut['x__to_float_or_none__mutmut_2'] = x__to_float_or_none__mutmut_2 # type: ignore # mutmut generated
mutants_x__to_float_or_none__mutmut['x__to_float_or_none__mutmut_3'] = x__to_float_or_none__mutmut_3 # type: ignore # mutmut generated
mutants_x__to_float_or_none__mutmut['x__to_float_or_none__mutmut_4'] = x__to_float_or_none__mutmut_4 # type: ignore # mutmut generated
mutants_x__catalog__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__catalog__mutmut)
def _catalog(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_orig(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_1(context: dict) -> list[Any]:
    reference = None
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_2(context: dict) -> list[Any]:
    reference = context.get("reference") and {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_3(context: dict) -> list[Any]:
    reference = context.get(None) or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_4(context: dict) -> list[Any]:
    reference = context.get("XXreferenceXX") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_5(context: dict) -> list[Any]:
    reference = context.get("REFERENCE") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_6(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = None
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_7(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") and []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_8(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get(None) or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_9(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("XXcreaturesXX") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_10(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("CREATURES") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_11(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") or []
    if creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(creatures)


def x__catalog__mutmut_12(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(None)
    return list(creatures)


def x__catalog__mutmut_13(context: dict) -> list[Any]:
    reference = context.get("reference") or {}
    creatures = reference.get("creatures") or []
    if not creatures:
        raise ToolError(_CATALOG_MISSING)
    return list(None)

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
mutants_x__catalog__mutmut['x__catalog__mutmut_10'] = x__catalog__mutmut_10 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_11'] = x__catalog__mutmut_11 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_12'] = x__catalog__mutmut_12 # type: ignore # mutmut generated
mutants_x__catalog__mutmut['x__catalog__mutmut_13'] = x__catalog__mutmut_13 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__filter_creatures__mutmut)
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


def x__filter_creatures__mutmut_orig(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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


def x__filter_creatures__mutmut_1(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = None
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


def x__filter_creatures__mutmut_2(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = None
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


def x__filter_creatures__mutmut_3(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(None)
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


def x__filter_creatures__mutmut_4(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is not None:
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


def x__filter_creatures__mutmut_5(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            break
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


def x__filter_creatures__mutmut_6(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None or cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_7(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_8(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr <= spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_9(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            break
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_10(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None or cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_11(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is None and cr > spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_12(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr >= spec.cr_max:
            continue
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_13(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            break
        if not _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_14(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if _match_region(creature, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_15(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(None, spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_16(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, None):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_17(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(spec.region):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_18(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
    matches: list[Any] = []
    for creature in creatures:
        cr = _extract_cr(creature)
        if cr is None:
            continue
        if spec.cr_min is not None and cr < spec.cr_min:
            continue
        if spec.cr_max is not None and cr > spec.cr_max:
            continue
        if not _match_region(creature, ):
            continue
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_19(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
            break
        if not _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_20(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
        if _match_edition(creature, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_21(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
        if not _match_edition(None, spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_22(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
        if not _match_edition(creature, None):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_23(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
        if not _match_edition(spec.edition):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_24(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
        if not _match_edition(creature, ):
            continue
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_25(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
            break
        matches.append(creature)
    return matches


def x__filter_creatures__mutmut_26(creatures: list[Any], spec: EncounterSpec) -> list[Any]:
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
        matches.append(None)
    return matches

mutants_x__filter_creatures__mutmut['_mutmut_orig'] = x__filter_creatures__mutmut_orig # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_1'] = x__filter_creatures__mutmut_1 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_2'] = x__filter_creatures__mutmut_2 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_3'] = x__filter_creatures__mutmut_3 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_4'] = x__filter_creatures__mutmut_4 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_5'] = x__filter_creatures__mutmut_5 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_6'] = x__filter_creatures__mutmut_6 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_7'] = x__filter_creatures__mutmut_7 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_8'] = x__filter_creatures__mutmut_8 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_9'] = x__filter_creatures__mutmut_9 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_10'] = x__filter_creatures__mutmut_10 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_11'] = x__filter_creatures__mutmut_11 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_12'] = x__filter_creatures__mutmut_12 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_13'] = x__filter_creatures__mutmut_13 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_14'] = x__filter_creatures__mutmut_14 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_15'] = x__filter_creatures__mutmut_15 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_16'] = x__filter_creatures__mutmut_16 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_17'] = x__filter_creatures__mutmut_17 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_18'] = x__filter_creatures__mutmut_18 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_19'] = x__filter_creatures__mutmut_19 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_20'] = x__filter_creatures__mutmut_20 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_21'] = x__filter_creatures__mutmut_21 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_22'] = x__filter_creatures__mutmut_22 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_23'] = x__filter_creatures__mutmut_23 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_24'] = x__filter_creatures__mutmut_24 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_25'] = x__filter_creatures__mutmut_25 # type: ignore # mutmut generated
mutants_x__filter_creatures__mutmut['x__filter_creatures__mutmut_26'] = x__filter_creatures__mutmut_26 # type: ignore # mutmut generated
mutants_x__match_region__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__match_region__mutmut)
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


def x__match_region__mutmut_orig(creature: Any, region: str | None) -> bool:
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


def x__match_region__mutmut_1(creature: Any, region: str | None) -> bool:
    if region is not None:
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


def x__match_region__mutmut_2(creature: Any, region: str | None) -> bool:
    if region is None:
        return False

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


def x__match_region__mutmut_3(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = None
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_4(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") and _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_5(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") and _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_6(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(None, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_7(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, None) or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_8(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get("regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_9(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, ) or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_10(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "XXregionsXX") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_11(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "REGIONS") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_12(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(None, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_13(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, None) or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_14(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get("environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_15(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, ) or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_16(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "XXenvironmentsXX") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_17(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "ENVIRONMENTS") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_18(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(None, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_19(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, None)
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_20(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get("habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_21(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, )
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_22(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "XXhabitatXX")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_23(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "HABITAT")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_24(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = None
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_25(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().upper() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_26(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(None).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_27(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region not in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_28(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return False
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_29(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) or re.search(rf"\b{re.escape(region)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_30(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(None, structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_31(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", None):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_32(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_33(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", ):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_34(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(None)}\b", structured.lower()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_35(creature: Any, region: str | None) -> bool:
    if region is None:
        return True

    structured = (
        _get(creature, "regions") or _get(creature, "environments") or _get(creature, "habitat")
    )
    if isinstance(structured, list | tuple | set):
        normalized_items = {str(item).strip().lower() for item in structured}
        if region in normalized_items:
            return True
    elif isinstance(structured, str) and re.search(rf"\b{re.escape(region)}\b", structured.upper()):
        return True

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_36(creature: Any, region: str | None) -> bool:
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
        return False

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_37(creature: Any, region: str | None) -> bool:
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

    searchable = None
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_38(creature: Any, region: str | None) -> bool:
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

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).upper()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_39(creature: Any, region: str | None) -> bool:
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

    searchable = " ".join(None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_40(creature: Any, region: str | None) -> bool:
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

    searchable = "XX XX".join(str(v) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_41(creature: Any, region: str | None) -> bool:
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

    searchable = " ".join(str(None) for v in _flatten(creature) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_42(creature: Any, region: str | None) -> bool:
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

    searchable = " ".join(str(v) for v in _flatten(None) if v is not None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_43(creature: Any, region: str | None) -> bool:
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

    searchable = " ".join(str(v) for v in _flatten(creature) if v is None).lower()
    return bool(re.search(rf"\b{re.escape(region)}\b", searchable))


def x__match_region__mutmut_44(creature: Any, region: str | None) -> bool:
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
    return bool(None)


def x__match_region__mutmut_45(creature: Any, region: str | None) -> bool:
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
    return bool(re.search(None, searchable))


def x__match_region__mutmut_46(creature: Any, region: str | None) -> bool:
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
    return bool(re.search(rf"\b{re.escape(region)}\b", None))


def x__match_region__mutmut_47(creature: Any, region: str | None) -> bool:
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
    return bool(re.search(searchable))


def x__match_region__mutmut_48(creature: Any, region: str | None) -> bool:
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
    return bool(re.search(rf"\b{re.escape(region)}\b", ))


def x__match_region__mutmut_49(creature: Any, region: str | None) -> bool:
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
    return bool(re.search(rf"\b{re.escape(None)}\b", searchable))

mutants_x__match_region__mutmut['_mutmut_orig'] = x__match_region__mutmut_orig # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_1'] = x__match_region__mutmut_1 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_2'] = x__match_region__mutmut_2 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_3'] = x__match_region__mutmut_3 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_4'] = x__match_region__mutmut_4 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_5'] = x__match_region__mutmut_5 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_6'] = x__match_region__mutmut_6 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_7'] = x__match_region__mutmut_7 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_8'] = x__match_region__mutmut_8 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_9'] = x__match_region__mutmut_9 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_10'] = x__match_region__mutmut_10 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_11'] = x__match_region__mutmut_11 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_12'] = x__match_region__mutmut_12 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_13'] = x__match_region__mutmut_13 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_14'] = x__match_region__mutmut_14 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_15'] = x__match_region__mutmut_15 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_16'] = x__match_region__mutmut_16 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_17'] = x__match_region__mutmut_17 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_18'] = x__match_region__mutmut_18 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_19'] = x__match_region__mutmut_19 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_20'] = x__match_region__mutmut_20 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_21'] = x__match_region__mutmut_21 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_22'] = x__match_region__mutmut_22 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_23'] = x__match_region__mutmut_23 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_24'] = x__match_region__mutmut_24 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_25'] = x__match_region__mutmut_25 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_26'] = x__match_region__mutmut_26 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_27'] = x__match_region__mutmut_27 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_28'] = x__match_region__mutmut_28 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_29'] = x__match_region__mutmut_29 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_30'] = x__match_region__mutmut_30 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_31'] = x__match_region__mutmut_31 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_32'] = x__match_region__mutmut_32 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_33'] = x__match_region__mutmut_33 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_34'] = x__match_region__mutmut_34 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_35'] = x__match_region__mutmut_35 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_36'] = x__match_region__mutmut_36 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_37'] = x__match_region__mutmut_37 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_38'] = x__match_region__mutmut_38 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_39'] = x__match_region__mutmut_39 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_40'] = x__match_region__mutmut_40 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_41'] = x__match_region__mutmut_41 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_42'] = x__match_region__mutmut_42 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_43'] = x__match_region__mutmut_43 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_44'] = x__match_region__mutmut_44 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_45'] = x__match_region__mutmut_45 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_46'] = x__match_region__mutmut_46 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_47'] = x__match_region__mutmut_47 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_48'] = x__match_region__mutmut_48 # type: ignore # mutmut generated
mutants_x__match_region__mutmut['x__match_region__mutmut_49'] = x__match_region__mutmut_49 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__match_edition__mutmut)
def _match_edition(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_orig(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_1(creature: Any, edition: str | None) -> bool:
    if edition is not None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_2(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return False

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_3(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = None
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_4(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = None
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_5(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") and _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_6(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(None, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_7(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, None) or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_8(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get("edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_9(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, ) or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_10(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "XXeditionXX") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_11(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "EDITION") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_12(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(None, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_13(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, None)
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_14(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get("document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_15(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, )
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_16(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "XXdocument_editionXX")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_17(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "DOCUMENT_EDITION")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_18(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_19(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(None).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_20(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() not in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_21(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = None
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_22(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_23(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = "XX XX".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_24(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(None) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_25(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(None) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_26(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", searchable) for alias in accepted)


def x__match_edition__mutmut_27(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(None)


def x__match_edition__mutmut_28(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(None, searchable) for alias in accepted)


def x__match_edition__mutmut_29(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", None) for alias in accepted)


def x__match_edition__mutmut_30(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(searchable) for alias in accepted)


def x__match_edition__mutmut_31(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(alias)}\b", ) for alias in accepted)


def x__match_edition__mutmut_32(creature: Any, edition: str | None) -> bool:
    if edition is None:
        return True

    accepted = _EDITION_ALIASES[edition]
    explicit = _get(creature, "edition") or _get(creature, "document_edition")
    if explicit is not None:
        return str(explicit).strip().casefold() in accepted

    searchable = " ".join(str(v) for v in _flatten(creature) if v is not None).casefold()
    return any(re.search(rf"\b{re.escape(None)}\b", searchable) for alias in accepted)

mutants_x__match_edition__mutmut['_mutmut_orig'] = x__match_edition__mutmut_orig # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_1'] = x__match_edition__mutmut_1 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_2'] = x__match_edition__mutmut_2 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_3'] = x__match_edition__mutmut_3 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_4'] = x__match_edition__mutmut_4 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_5'] = x__match_edition__mutmut_5 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_6'] = x__match_edition__mutmut_6 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_7'] = x__match_edition__mutmut_7 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_8'] = x__match_edition__mutmut_8 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_9'] = x__match_edition__mutmut_9 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_10'] = x__match_edition__mutmut_10 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_11'] = x__match_edition__mutmut_11 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_12'] = x__match_edition__mutmut_12 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_13'] = x__match_edition__mutmut_13 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_14'] = x__match_edition__mutmut_14 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_15'] = x__match_edition__mutmut_15 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_16'] = x__match_edition__mutmut_16 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_17'] = x__match_edition__mutmut_17 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_18'] = x__match_edition__mutmut_18 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_19'] = x__match_edition__mutmut_19 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_20'] = x__match_edition__mutmut_20 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_21'] = x__match_edition__mutmut_21 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_22'] = x__match_edition__mutmut_22 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_23'] = x__match_edition__mutmut_23 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_24'] = x__match_edition__mutmut_24 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_25'] = x__match_edition__mutmut_25 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_26'] = x__match_edition__mutmut_26 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_27'] = x__match_edition__mutmut_27 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_28'] = x__match_edition__mutmut_28 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_29'] = x__match_edition__mutmut_29 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_30'] = x__match_edition__mutmut_30 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_31'] = x__match_edition__mutmut_31 # type: ignore # mutmut generated
mutants_x__match_edition__mutmut['x__match_edition__mutmut_32'] = x__match_edition__mutmut_32 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__render_creature__mutmut)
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


def x__render_creature__mutmut_orig(creature: Any, spec: EncounterSpec) -> str:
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


def x__render_creature__mutmut_1(creature: Any, spec: EncounterSpec) -> str:
    name = None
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


def x__render_creature__mutmut_2(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") and "Unknown Creature"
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


def x__render_creature__mutmut_3(creature: Any, spec: EncounterSpec) -> str:
    name = _get(None, "name") or "Unknown Creature"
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


def x__render_creature__mutmut_4(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, None) or "Unknown Creature"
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


def x__render_creature__mutmut_5(creature: Any, spec: EncounterSpec) -> str:
    name = _get("name") or "Unknown Creature"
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


def x__render_creature__mutmut_6(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, ) or "Unknown Creature"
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


def x__render_creature__mutmut_7(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "XXnameXX") or "Unknown Creature"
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


def x__render_creature__mutmut_8(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "NAME") or "Unknown Creature"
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


def x__render_creature__mutmut_9(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "XXUnknown CreatureXX"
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


def x__render_creature__mutmut_10(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "unknown creature"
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


def x__render_creature__mutmut_11(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "UNKNOWN CREATURE"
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


def x__render_creature__mutmut_12(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = None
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


def x__render_creature__mutmut_13(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(None)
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


def x__render_creature__mutmut_14(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = None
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


def x__render_creature__mutmut_15(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(None, "size")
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


def x__render_creature__mutmut_16(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, None)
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


def x__render_creature__mutmut_17(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get("size")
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


def x__render_creature__mutmut_18(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, )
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


def x__render_creature__mutmut_19(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "XXsizeXX")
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


def x__render_creature__mutmut_20(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "SIZE")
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


def x__render_creature__mutmut_21(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = None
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


def x__render_creature__mutmut_22(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(None, "type")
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


def x__render_creature__mutmut_23(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, None)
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


def x__render_creature__mutmut_24(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get("type")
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


def x__render_creature__mutmut_25(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, )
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


def x__render_creature__mutmut_26(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "XXtypeXX")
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


def x__render_creature__mutmut_27(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "TYPE")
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


def x__render_creature__mutmut_28(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = None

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


def x__render_creature__mutmut_29(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(None, "alignment")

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


def x__render_creature__mutmut_30(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, None)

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


def x__render_creature__mutmut_31(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get("alignment")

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


def x__render_creature__mutmut_32(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, )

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


def x__render_creature__mutmut_33(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "XXalignmentXX")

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


def x__render_creature__mutmut_34(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "ALIGNMENT")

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


def x__render_creature__mutmut_35(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = None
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


def x__render_creature__mutmut_36(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = [
        "XXRandom EncounterXX",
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


def x__render_creature__mutmut_37(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = [
        "random encounter",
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


def x__render_creature__mutmut_38(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = [
        "RANDOM ENCOUNTER",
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


def x__render_creature__mutmut_39(creature: Any, spec: EncounterSpec) -> str:
    name = _get(creature, "name") or "Unknown Creature"
    cr = _extract_cr(creature)
    size = _get(creature, "size")
    creature_type = _get(creature, "type")
    alignment = _get(creature, "alignment")

    lines = [
        "Random Encounter",
        "XXXX",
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


def x__render_creature__mutmut_40(creature: Any, spec: EncounterSpec) -> str:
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
    if cr is None:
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


def x__render_creature__mutmut_41(creature: Any, spec: EncounterSpec) -> str:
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
        lines.append(None)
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


def x__render_creature__mutmut_42(creature: Any, spec: EncounterSpec) -> str:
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
        lines.append(None)
    if creature_type:
        lines.append(f"Type: {creature_type}")
    if alignment:
        lines.append(f"Alignment: {alignment}")
    if spec.region is not None:
        lines.append(f"Region Filter: {spec.region}")
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def x__render_creature__mutmut_43(creature: Any, spec: EncounterSpec) -> str:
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
        lines.append(None)
    if alignment:
        lines.append(f"Alignment: {alignment}")
    if spec.region is not None:
        lines.append(f"Region Filter: {spec.region}")
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def x__render_creature__mutmut_44(creature: Any, spec: EncounterSpec) -> str:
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
        lines.append(None)
    if spec.region is not None:
        lines.append(f"Region Filter: {spec.region}")
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def x__render_creature__mutmut_45(creature: Any, spec: EncounterSpec) -> str:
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
    if spec.region is None:
        lines.append(f"Region Filter: {spec.region}")
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def x__render_creature__mutmut_46(creature: Any, spec: EncounterSpec) -> str:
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
        lines.append(None)
    if spec.edition is not None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def x__render_creature__mutmut_47(creature: Any, spec: EncounterSpec) -> str:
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
    if spec.edition is None:
        lines.append(f"Edition Filter: {spec.edition}")

    return "\n".join(lines)


def x__render_creature__mutmut_48(creature: Any, spec: EncounterSpec) -> str:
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
        lines.append(None)

    return "\n".join(lines)


def x__render_creature__mutmut_49(creature: Any, spec: EncounterSpec) -> str:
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

    return "\n".join(None)


def x__render_creature__mutmut_50(creature: Any, spec: EncounterSpec) -> str:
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

    return "XX\nXX".join(lines)

mutants_x__render_creature__mutmut['_mutmut_orig'] = x__render_creature__mutmut_orig # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_1'] = x__render_creature__mutmut_1 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_2'] = x__render_creature__mutmut_2 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_3'] = x__render_creature__mutmut_3 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_4'] = x__render_creature__mutmut_4 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_5'] = x__render_creature__mutmut_5 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_6'] = x__render_creature__mutmut_6 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_7'] = x__render_creature__mutmut_7 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_8'] = x__render_creature__mutmut_8 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_9'] = x__render_creature__mutmut_9 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_10'] = x__render_creature__mutmut_10 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_11'] = x__render_creature__mutmut_11 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_12'] = x__render_creature__mutmut_12 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_13'] = x__render_creature__mutmut_13 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_14'] = x__render_creature__mutmut_14 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_15'] = x__render_creature__mutmut_15 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_16'] = x__render_creature__mutmut_16 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_17'] = x__render_creature__mutmut_17 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_18'] = x__render_creature__mutmut_18 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_19'] = x__render_creature__mutmut_19 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_20'] = x__render_creature__mutmut_20 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_21'] = x__render_creature__mutmut_21 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_22'] = x__render_creature__mutmut_22 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_23'] = x__render_creature__mutmut_23 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_24'] = x__render_creature__mutmut_24 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_25'] = x__render_creature__mutmut_25 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_26'] = x__render_creature__mutmut_26 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_27'] = x__render_creature__mutmut_27 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_28'] = x__render_creature__mutmut_28 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_29'] = x__render_creature__mutmut_29 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_30'] = x__render_creature__mutmut_30 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_31'] = x__render_creature__mutmut_31 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_32'] = x__render_creature__mutmut_32 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_33'] = x__render_creature__mutmut_33 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_34'] = x__render_creature__mutmut_34 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_35'] = x__render_creature__mutmut_35 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_36'] = x__render_creature__mutmut_36 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_37'] = x__render_creature__mutmut_37 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_38'] = x__render_creature__mutmut_38 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_39'] = x__render_creature__mutmut_39 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_40'] = x__render_creature__mutmut_40 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_41'] = x__render_creature__mutmut_41 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_42'] = x__render_creature__mutmut_42 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_43'] = x__render_creature__mutmut_43 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_44'] = x__render_creature__mutmut_44 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_45'] = x__render_creature__mutmut_45 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_46'] = x__render_creature__mutmut_46 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_47'] = x__render_creature__mutmut_47 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_48'] = x__render_creature__mutmut_48 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_49'] = x__render_creature__mutmut_49 # type: ignore # mutmut generated
mutants_x__render_creature__mutmut['x__render_creature__mutmut_50'] = x__render_creature__mutmut_50 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__extract_cr__mutmut)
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


def x__extract_cr__mutmut_orig(creature: Any) -> float | None:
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


def x__extract_cr__mutmut_1(creature: Any) -> float | None:
    for key in ("XXcrXX", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_2(creature: Any) -> float | None:
    for key in ("CR", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_3(creature: Any) -> float | None:
    for key in ("cr", "XXchallenge_ratingXX", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_4(creature: Any) -> float | None:
    for key in ("cr", "CHALLENGE_RATING", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_5(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "XXchallengeXX"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_6(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "CHALLENGE"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_7(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = None
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_8(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(None, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_9(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, None)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_10(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_11(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, )
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_12(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is not None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_13(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            break
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_14(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(None)
        parsed = _extract_cr_value(str(value))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_15(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = None
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_16(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(None)
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_17(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(None))
        if parsed is not None:
            return parsed
    return None


def x__extract_cr__mutmut_18(creature: Any) -> float | None:
    for key in ("cr", "challenge_rating", "challenge"):
        value = _get(creature, key)
        if value is None:
            continue
        if isinstance(value, int | float):
            return float(value)
        parsed = _extract_cr_value(str(value))
        if parsed is None:
            return parsed
    return None

mutants_x__extract_cr__mutmut['_mutmut_orig'] = x__extract_cr__mutmut_orig # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_1'] = x__extract_cr__mutmut_1 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_2'] = x__extract_cr__mutmut_2 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_3'] = x__extract_cr__mutmut_3 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_4'] = x__extract_cr__mutmut_4 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_5'] = x__extract_cr__mutmut_5 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_6'] = x__extract_cr__mutmut_6 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_7'] = x__extract_cr__mutmut_7 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_8'] = x__extract_cr__mutmut_8 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_9'] = x__extract_cr__mutmut_9 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_10'] = x__extract_cr__mutmut_10 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_11'] = x__extract_cr__mutmut_11 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_12'] = x__extract_cr__mutmut_12 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_13'] = x__extract_cr__mutmut_13 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_14'] = x__extract_cr__mutmut_14 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_15'] = x__extract_cr__mutmut_15 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_16'] = x__extract_cr__mutmut_16 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_17'] = x__extract_cr__mutmut_17 # type: ignore # mutmut generated
mutants_x__extract_cr__mutmut['x__extract_cr__mutmut_18'] = x__extract_cr__mutmut_18 # type: ignore # mutmut generated
mutants_x__extract_cr_value__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__extract_cr_value__mutmut)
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


def x__extract_cr_value__mutmut_orig(text: str) -> float | None:
    cleaned = text.strip()
    if not cleaned:
        return None
    if cleaned in _FRACTION_MAP:
        return _FRACTION_MAP[cleaned]
    try:
        return float(cleaned)
    except ValueError:
        return None


def x__extract_cr_value__mutmut_1(text: str) -> float | None:
    cleaned = None
    if not cleaned:
        return None
    if cleaned in _FRACTION_MAP:
        return _FRACTION_MAP[cleaned]
    try:
        return float(cleaned)
    except ValueError:
        return None


def x__extract_cr_value__mutmut_2(text: str) -> float | None:
    cleaned = text.strip()
    if cleaned:
        return None
    if cleaned in _FRACTION_MAP:
        return _FRACTION_MAP[cleaned]
    try:
        return float(cleaned)
    except ValueError:
        return None


def x__extract_cr_value__mutmut_3(text: str) -> float | None:
    cleaned = text.strip()
    if not cleaned:
        return None
    if cleaned not in _FRACTION_MAP:
        return _FRACTION_MAP[cleaned]
    try:
        return float(cleaned)
    except ValueError:
        return None


def x__extract_cr_value__mutmut_4(text: str) -> float | None:
    cleaned = text.strip()
    if not cleaned:
        return None
    if cleaned in _FRACTION_MAP:
        return _FRACTION_MAP[cleaned]
    try:
        return float(None)
    except ValueError:
        return None

mutants_x__extract_cr_value__mutmut['_mutmut_orig'] = x__extract_cr_value__mutmut_orig # type: ignore # mutmut generated
mutants_x__extract_cr_value__mutmut['x__extract_cr_value__mutmut_1'] = x__extract_cr_value__mutmut_1 # type: ignore # mutmut generated
mutants_x__extract_cr_value__mutmut['x__extract_cr_value__mutmut_2'] = x__extract_cr_value__mutmut_2 # type: ignore # mutmut generated
mutants_x__extract_cr_value__mutmut['x__extract_cr_value__mutmut_3'] = x__extract_cr_value__mutmut_3 # type: ignore # mutmut generated
mutants_x__extract_cr_value__mutmut['x__extract_cr_value__mutmut_4'] = x__extract_cr_value__mutmut_4 # type: ignore # mutmut generated
mutants_x__get__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__get__mutmut)
def _get(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, key, None)


def x__get__mutmut_orig(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, key, None)


def x__get__mutmut_1(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(None)
    return getattr(obj, key, None)


def x__get__mutmut_2(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(None, key, None)


def x__get__mutmut_3(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, None, None)


def x__get__mutmut_4(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(key, None)


def x__get__mutmut_5(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, None)


def x__get__mutmut_6(obj: Any, key: str) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, key, )

mutants_x__get__mutmut['_mutmut_orig'] = x__get__mutmut_orig # type: ignore # mutmut generated
mutants_x__get__mutmut['x__get__mutmut_1'] = x__get__mutmut_1 # type: ignore # mutmut generated
mutants_x__get__mutmut['x__get__mutmut_2'] = x__get__mutmut_2 # type: ignore # mutmut generated
mutants_x__get__mutmut['x__get__mutmut_3'] = x__get__mutmut_3 # type: ignore # mutmut generated
mutants_x__get__mutmut['x__get__mutmut_4'] = x__get__mutmut_4 # type: ignore # mutmut generated
mutants_x__get__mutmut['x__get__mutmut_5'] = x__get__mutmut_5 # type: ignore # mutmut generated
mutants_x__get__mutmut['x__get__mutmut_6'] = x__get__mutmut_6 # type: ignore # mutmut generated
mutants_x__flatten__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__flatten__mutmut)
def _flatten(value: Any):
    if isinstance(value, Mapping):
        for v in value.values():
            yield from _flatten(v)
    elif isinstance(value, list | tuple | set):
        for v in value:
            yield from _flatten(v)
    else:
        yield value


def x__flatten__mutmut_orig(value: Any):
    if isinstance(value, Mapping):
        for v in value.values():
            yield from _flatten(v)
    elif isinstance(value, list | tuple | set):
        for v in value:
            yield from _flatten(v)
    else:
        yield value


def x__flatten__mutmut_1(value: Any):
    if isinstance(value, Mapping):
        for v in value.values():
            yield from _flatten(None)
    elif isinstance(value, list | tuple | set):
        for v in value:
            yield from _flatten(v)
    else:
        yield value


def x__flatten__mutmut_2(value: Any):
    if isinstance(value, Mapping):
        for v in value.values():
            yield from _flatten(v)
    elif isinstance(value, list | tuple | set):
        for v in value:
            yield from _flatten(None)
    else:
        yield value

mutants_x__flatten__mutmut['_mutmut_orig'] = x__flatten__mutmut_orig # type: ignore # mutmut generated
mutants_x__flatten__mutmut['x__flatten__mutmut_1'] = x__flatten__mutmut_1 # type: ignore # mutmut generated
mutants_x__flatten__mutmut['x__flatten__mutmut_2'] = x__flatten__mutmut_2 # type: ignore # mutmut generated
