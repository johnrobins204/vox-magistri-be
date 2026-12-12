# app/intelligence/tools/roll.py
"""
`/roll` tool: a small dice parser (REQ-0008, SPEC-0007 WP-3).

Grammar (case-insensitive; whitespace only between terms, around `+` and `-`):
    expr := term (('+'|'-') term)*
    term := dice | INT | 'adv' | 'dis' | ABILITY
    dice := INT? 'd' INT (('kh'|'kl') INT)?
    INT  := [0-9]{1,4}
    ABILITY := 'str' | 'dex' | 'con' | 'int' | 'wis' | 'cha'
`adv` is `2d20kh1`, `dis` is `2d20kl1`. Blank args mean `1d20`. A bare ability
word means `1d20+<ability>`. An ability term adds the session character's
modifier and needs that character (REQ-0022, SPEC-0017).

`evaluate` is pure apart from the injected rng, which is only ever asked for
`rng.randint(1, sides)`. Syntax is checked for the whole expression before any
bound, and bounds before any roll. `run` reads the character store only when
the expression has an ability term, after those checks.
"""

import random
import re
from typing import Any

from app.intelligence.character_mods import (
    ABILITIES,
    NO_CHARACTER,
    ability_modifiers,
    require_character,
)
from app.intelligence.tools import ToolError

NAME = "roll"
DESCRIPTION = "Roll dice, e.g. 2d6+3 (a bare /roll rolls 1d20)."

_DEFAULT_RNG = random.Random()

DEFAULT_EXPR = "1d20"
MAX_EXPR_LENGTH = 64
MAX_TERMS = 10
MAX_DICE_PER_TERM = 100
MAX_TOTAL_DICE = 100
MIN_SIDES = 2
MAX_SIDES = 1000
MAX_CONSTANT = 1000

USAGE = "Usage: /roll [NdM[kh|klK]][+/-...] (e.g. 2d6+3, adv)"

HELP = (
    "adv rolls 2d20 and keeps the higher, dis keeps the lower. "
    "Ability words str, dex, con, int, wis, cha add that ability's modifier from "
    "your session character, e.g. /roll 1d20+dex (a bare ability word rolls 1d20 plus it). "
    "Ability terms need a character on this session."
)

INVALID = f"Invalid dice expression.  Use {USAGE}"

_ABILITY_WORDS = tuple(name.lower() for name in ABILITIES)

_TERM_RE = re.compile(
    r"(?:(?P<count>[0-9]{1,4})?d(?P<sides>[0-9]{1,4})(?:(?P<mode>kh|kl)(?P<keep>[0-9]{1,4}))?"
    r"|(?P<word>adv|dis)"
    r"|(?P<ability>" + "|".join(_ABILITY_WORDS) + r")"
    r"|(?P<const>[0-9]{1,4}))"
)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_run__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run__mutmut)
def run(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_orig(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_1(args: str, context: dict) -> dict[str, Any]:
    if args.strip().upper() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_2(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() != "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_3(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "XXhelpXX":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_4(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "HELP":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_5(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"XXtextXX": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_6(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"TEXT": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_7(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "XXmetaXX": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_8(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "META": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_9(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"XXtoolXX": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_10(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"TOOL": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_11(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "XXhelpXX": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_12(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "HELP": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_13(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": False}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_14(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = None
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_15(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get(None)
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_16(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("XXrngXX")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_17(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("RNG")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_18(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is not None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_19(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = None
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_20(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = None
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_21(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(None)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_22(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = ""
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_23(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(None):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_24(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["XXkindXX"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_25(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["KIND"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_26(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] != "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_27(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "XXabilityXX" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_28(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ABILITY" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_29(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = None
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_30(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(None)
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_31(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(None))
    return _roll(normalized, specs, rng, mods)


def x_run__mutmut_32(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(None, specs, rng, mods)


def x_run__mutmut_33(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, None, rng, mods)


def x_run__mutmut_34(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, None, mods)


def x_run__mutmut_35(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, None)


def x_run__mutmut_36(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(specs, rng, mods)


def x_run__mutmut_37(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, rng, mods)


def x_run__mutmut_38(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, mods)


def x_run__mutmut_39(args: str, context: dict) -> dict[str, Any]:
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    rng = context.get("rng")
    if rng is None:
        rng = _DEFAULT_RNG
    normalized, specs = _prepare(args)
    mods = None
    if any(spec["kind"] == "ability" for spec in specs):
        mods = ability_modifiers(require_character(context))
    return _roll(normalized, specs, rng, )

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
mutants_x_preflight__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_preflight__mutmut)
def preflight(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_orig(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_1(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().upper() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_2(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() != "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_3(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "XXhelpXX":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_4(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "HELP":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_5(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"XXtextXX": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_6(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"TEXT": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_7(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "XXmetaXX": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_8(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "META": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_9(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"XXtoolXX": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_10(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"TOOL": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_11(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "XXhelpXX": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_12(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "HELP": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_13(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": False, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_14(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "XXpreflightXX": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_15(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "PREFLIGHT": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_16(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": False}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_17(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = None
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_18(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(None)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_19(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(None):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_20(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["XXkindXX"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_21(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["KIND"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_22(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] != "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_23(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "XXabilityXX" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_24(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ABILITY" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_25(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(None)
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_26(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(None))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_27(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "XXtextXX": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_28(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "TEXT": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_29(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "XXmetaXX": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_30(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "META": {"tool": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_31(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"XXtoolXX": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_32(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"TOOL": NAME, "expression": normalized, "preflight": True},
    }


def x_preflight__mutmut_33(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "XXexpressionXX": normalized, "preflight": True},
    }


def x_preflight__mutmut_34(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "EXPRESSION": normalized, "preflight": True},
    }


def x_preflight__mutmut_35(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "XXpreflightXX": True},
    }


def x_preflight__mutmut_36(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "PREFLIGHT": True},
    }


def x_preflight__mutmut_37(args: str, context: dict) -> dict[str, Any]:
    """Validate syntax, bounds and ability availability without rolling."""
    if args.strip().lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True, "preflight": True}}
    normalized, specs = _prepare(args)
    if any(spec["kind"] == "ability" for spec in specs):
        ability_modifiers(require_character(context))
    return {
        "text": normalized,
        "meta": {"tool": NAME, "expression": normalized, "preflight": False},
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
mutants_x_evaluate__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_evaluate__mutmut)
def evaluate(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, specs, rng, mods)


def x_evaluate__mutmut_orig(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, specs, rng, mods)


def x_evaluate__mutmut_1(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = None
    return _roll(normalized, specs, rng, mods)


def x_evaluate__mutmut_2(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(None)
    return _roll(normalized, specs, rng, mods)


def x_evaluate__mutmut_3(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(None, specs, rng, mods)


def x_evaluate__mutmut_4(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, None, rng, mods)


def x_evaluate__mutmut_5(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, specs, None, mods)


def x_evaluate__mutmut_6(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, specs, rng, None)


def x_evaluate__mutmut_7(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(specs, rng, mods)


def x_evaluate__mutmut_8(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, rng, mods)


def x_evaluate__mutmut_9(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, specs, mods)


def x_evaluate__mutmut_10(expr: str, rng: Any, mods: dict[str, int] | None = None) -> dict[str, Any]:
    normalized, specs = _prepare(expr)
    return _roll(normalized, specs, rng, )

mutants_x_evaluate__mutmut['_mutmut_orig'] = x_evaluate__mutmut_orig # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_1'] = x_evaluate__mutmut_1 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_2'] = x_evaluate__mutmut_2 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_3'] = x_evaluate__mutmut_3 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_4'] = x_evaluate__mutmut_4 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_5'] = x_evaluate__mutmut_5 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_6'] = x_evaluate__mutmut_6 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_7'] = x_evaluate__mutmut_7 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_8'] = x_evaluate__mutmut_8 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_9'] = x_evaluate__mutmut_9 # type: ignore # mutmut generated
mutants_x_evaluate__mutmut['x_evaluate__mutmut_10'] = x_evaluate__mutmut_10 # type: ignore # mutmut generated
mutants_x__prepare__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__prepare__mutmut)
def _prepare(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_orig(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_1(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = None
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_2(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) >= MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_3(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(None)
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_4(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = None
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_5(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() and DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_6(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.upper() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_7(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text not in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_8(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = None
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_9(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = None
    return normalized, _parse(text)


def x__prepare__mutmut_10(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(None, "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_11(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", None, text)
    return normalized, _parse(text)


def x__prepare__mutmut_12(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", None)
    return normalized, _parse(text)


def x__prepare__mutmut_13(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub("", text)
    return normalized, _parse(text)


def x__prepare__mutmut_14(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", text)
    return normalized, _parse(text)


def x__prepare__mutmut_15(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", )
    return normalized, _parse(text)


def x__prepare__mutmut_16(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"XX\s+XX", "", text)
    return normalized, _parse(text)


def x__prepare__mutmut_17(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "XXXX", text)
    return normalized, _parse(text)


def x__prepare__mutmut_18(expr: str) -> tuple[str, list[dict[str, Any]]]:
    """Length and syntax/bound checks. Returns (normalized expression, parsed specs)."""
    text = expr.strip()
    if len(text) > MAX_EXPR_LENGTH:
        raise ToolError(f"Expression too long (max {MAX_EXPR_LENGTH} characters)")
    text = text.lower() or DEFAULT_EXPR
    if text in _ABILITY_WORDS:
        text = f"{DEFAULT_EXPR}+{text}"
    normalized = re.sub(r"\s+", "", text)
    return normalized, _parse(None)

mutants_x__prepare__mutmut['_mutmut_orig'] = x__prepare__mutmut_orig # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_1'] = x__prepare__mutmut_1 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_2'] = x__prepare__mutmut_2 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_3'] = x__prepare__mutmut_3 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_4'] = x__prepare__mutmut_4 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_5'] = x__prepare__mutmut_5 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_6'] = x__prepare__mutmut_6 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_7'] = x__prepare__mutmut_7 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_8'] = x__prepare__mutmut_8 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_9'] = x__prepare__mutmut_9 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_10'] = x__prepare__mutmut_10 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_11'] = x__prepare__mutmut_11 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_12'] = x__prepare__mutmut_12 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_13'] = x__prepare__mutmut_13 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_14'] = x__prepare__mutmut_14 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_15'] = x__prepare__mutmut_15 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_16'] = x__prepare__mutmut_16 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_17'] = x__prepare__mutmut_17 # type: ignore # mutmut generated
mutants_x__prepare__mutmut['x__prepare__mutmut_18'] = x__prepare__mutmut_18 # type: ignore # mutmut generated
mutants_x__roll__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__roll__mutmut)
def _roll(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_orig(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_1(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None or any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_2(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is not None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_3(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(None):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_4(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["XXkindXX"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_5(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["KIND"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_6(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] != "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_7(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "XXabilityXX" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_8(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ABILITY" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_9(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(None)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_10(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = None
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_11(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = None
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_12(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = None
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_13(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 1
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_14(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(None):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_15(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = None
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_16(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(None, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_17(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, None, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_18(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, None)
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_19(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_20(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_21(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, )
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_22(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods and {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_23(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(None)
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_24(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if (index == 0) and False else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_25(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if (index == 0) or True else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_26(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index != 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_27(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 1 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_28(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['XXsignXX']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_29(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['SIGN']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_30(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(None)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_31(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total = meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_32(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total -= meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_33(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if (spec["sign"] == "+") and False else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_34(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if (spec["sign"] == "+") or True else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_35(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["XXvalueXX"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_36(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["VALUE"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_37(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["XXsignXX"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_38(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["SIGN"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_39(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] != "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_40(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "XX+XX" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_41(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else +meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_42(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["XXvalueXX"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_43(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["VALUE"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_44(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "XXtextXX": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_45(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "TEXT": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_46(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(None)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_47(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {'XXXX'.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_48(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "XXmetaXX": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_49(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "META": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_50(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "XXtoolXX": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_51(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "TOOL": NAME,
            "expression": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_52(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "XXexpressionXX": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_53(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "EXPRESSION": normalized,
            "total": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_54(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "XXtotalXX": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_55(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "TOTAL": total,
            "terms": term_metas,
        },
    }


def x__roll__mutmut_56(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "XXtermsXX": term_metas,
        },
    }


def x__roll__mutmut_57(
    normalized: str,
    specs: list[dict[str, Any]],
    rng: Any,
    mods: dict[str, int] | None,
) -> dict[str, Any]:
    if mods is None and any(spec["kind"] == "ability" for spec in specs):
        raise ToolError(NO_CHARACTER)

    pieces: list[str] = []
    term_metas: list[dict[str, Any]] = []
    total = 0
    for index, spec in enumerate(specs):
        body, meta = _roll_term(spec, rng, mods or {})
        pieces.append(body if index == 0 else f" {spec['sign']} {body}")
        term_metas.append(meta)
        total += meta["value"] if spec["sign"] == "+" else -meta["value"]

    return {
        "text": f"{normalized}: {''.join(pieces)} = {total}",
        "meta": {
            "tool": NAME,
            "expression": normalized,
            "total": total,
            "TERMS": term_metas,
        },
    }

mutants_x__roll__mutmut['_mutmut_orig'] = x__roll__mutmut_orig # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_1'] = x__roll__mutmut_1 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_2'] = x__roll__mutmut_2 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_3'] = x__roll__mutmut_3 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_4'] = x__roll__mutmut_4 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_5'] = x__roll__mutmut_5 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_6'] = x__roll__mutmut_6 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_7'] = x__roll__mutmut_7 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_8'] = x__roll__mutmut_8 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_9'] = x__roll__mutmut_9 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_10'] = x__roll__mutmut_10 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_11'] = x__roll__mutmut_11 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_12'] = x__roll__mutmut_12 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_13'] = x__roll__mutmut_13 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_14'] = x__roll__mutmut_14 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_15'] = x__roll__mutmut_15 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_16'] = x__roll__mutmut_16 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_17'] = x__roll__mutmut_17 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_18'] = x__roll__mutmut_18 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_19'] = x__roll__mutmut_19 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_20'] = x__roll__mutmut_20 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_21'] = x__roll__mutmut_21 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_22'] = x__roll__mutmut_22 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_23'] = x__roll__mutmut_23 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_24'] = x__roll__mutmut_24 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_25'] = x__roll__mutmut_25 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_26'] = x__roll__mutmut_26 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_27'] = x__roll__mutmut_27 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_28'] = x__roll__mutmut_28 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_29'] = x__roll__mutmut_29 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_30'] = x__roll__mutmut_30 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_31'] = x__roll__mutmut_31 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_32'] = x__roll__mutmut_32 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_33'] = x__roll__mutmut_33 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_34'] = x__roll__mutmut_34 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_35'] = x__roll__mutmut_35 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_36'] = x__roll__mutmut_36 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_37'] = x__roll__mutmut_37 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_38'] = x__roll__mutmut_38 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_39'] = x__roll__mutmut_39 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_40'] = x__roll__mutmut_40 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_41'] = x__roll__mutmut_41 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_42'] = x__roll__mutmut_42 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_43'] = x__roll__mutmut_43 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_44'] = x__roll__mutmut_44 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_45'] = x__roll__mutmut_45 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_46'] = x__roll__mutmut_46 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_47'] = x__roll__mutmut_47 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_48'] = x__roll__mutmut_48 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_49'] = x__roll__mutmut_49 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_50'] = x__roll__mutmut_50 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_51'] = x__roll__mutmut_51 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_52'] = x__roll__mutmut_52 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_53'] = x__roll__mutmut_53 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_54'] = x__roll__mutmut_54 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_55'] = x__roll__mutmut_55 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_56'] = x__roll__mutmut_56 # type: ignore # mutmut generated
mutants_x__roll__mutmut['x__roll__mutmut_57'] = x__roll__mutmut_57 # type: ignore # mutmut generated
mutants_x__parse__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse__mutmut)
def _parse(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_orig(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_1(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = None
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_2(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(None, text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_3(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", None)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_4(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_5(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", )
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_6(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.rsplit(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_7(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"XX\s*([+-])\s*XX", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_8(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = None
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_9(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[1::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_10(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::3]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_11(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = None

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_12(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["XX+XX", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_13(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[2::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_14(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::3]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_15(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = None
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_16(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = None
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_17(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(None)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_18(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is not None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_19(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(None)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_20(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(None)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_21(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) >= MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_22(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(None)

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_23(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = None

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_24(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(None, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_25(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, None) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_26(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_27(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, ) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_28(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(None, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_29(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, None, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_30(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=None)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_31(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_32(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_33(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, )]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_34(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=False)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_35(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = None
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_36(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(None)
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_37(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["XXcountXX"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_38(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["COUNT"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_39(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["XXkindXX"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_40(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["KIND"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_41(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] != "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_42(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "XXdiceXX")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_43(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "DICE")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_44(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice >= MAX_TOTAL_DICE:
        raise ToolError(f"Total dice must be at most {MAX_TOTAL_DICE}")
    return specs


def x__parse__mutmut_45(text: str) -> list[dict[str, Any]]:
    """Syntax first (every term), then term count, then per-term bounds, then total dice."""
    pieces = re.split(r"\s*([+-])\s*", text)
    raws = pieces[0::2]
    signs = ["+", *pieces[1::2]]

    matches = []
    for raw in raws:
        match = _TERM_RE.fullmatch(raw)
        if match is None:
            raise ToolError(USAGE)
        matches.append(match)

    if len(matches) > MAX_TERMS:
        raise ToolError(f"At most {MAX_TERMS} terms")

    specs = [_check_term(sign, match) for sign, match in zip(signs, matches, strict=True)]

    total_dice = sum(spec["count"] for spec in specs if spec["kind"] == "dice")
    if total_dice > MAX_TOTAL_DICE:
        raise ToolError(None)
    return specs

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
mutants_x__parse__mutmut['x__parse__mutmut_26'] = x__parse__mutmut_26 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_27'] = x__parse__mutmut_27 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_28'] = x__parse__mutmut_28 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_29'] = x__parse__mutmut_29 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_30'] = x__parse__mutmut_30 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_31'] = x__parse__mutmut_31 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_32'] = x__parse__mutmut_32 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_33'] = x__parse__mutmut_33 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_34'] = x__parse__mutmut_34 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_35'] = x__parse__mutmut_35 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_36'] = x__parse__mutmut_36 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_37'] = x__parse__mutmut_37 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_38'] = x__parse__mutmut_38 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_39'] = x__parse__mutmut_39 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_40'] = x__parse__mutmut_40 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_41'] = x__parse__mutmut_41 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_42'] = x__parse__mutmut_42 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_43'] = x__parse__mutmut_43 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_44'] = x__parse__mutmut_44 # type: ignore # mutmut generated
mutants_x__parse__mutmut['x__parse__mutmut_45'] = x__parse__mutmut_45 # type: ignore # mutmut generated
mutants_x__check_term__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__check_term__mutmut)
def _check_term(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_orig(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_1(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group(None) is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_2(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("XXwordXX") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_3(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("WORD") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_4(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_5(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "XXkindXX": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_6(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "KIND": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_7(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "XXdiceXX",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_8(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "DICE",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_9(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "XXsignXX": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_10(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "SIGN": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_11(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "XXcountXX": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_12(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "COUNT": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_13(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 3,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_14(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "XXsidesXX": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_15(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "SIDES": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_16(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 21,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_17(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "XXkeepXX": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_18(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "KEEP": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_19(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 2,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_20(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "XXlowestXX": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_21(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "LOWEST": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_22(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group(None) == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_23(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("XXwordXX") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_24(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("WORD") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_25(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") != "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_26(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "XXdisXX",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_27(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "DIS",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_28(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group(None) is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_29(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("XXabilityXX") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_30(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ABILITY") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_31(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_32(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"XXkindXX": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_33(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"KIND": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_34(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "XXabilityXX", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_35(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ABILITY", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_36(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "XXsignXX": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_37(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "SIGN": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_38(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "XXabilityXX": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_39(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ABILITY": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_40(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").lower()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_41(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group(None).upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_42(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("XXabilityXX").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_43(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ABILITY").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_44(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group(None) is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_45(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("XXsidesXX") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_46(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("SIDES") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_47(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is not None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_48(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = None
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_49(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(None)
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_50(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group(None))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_51(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("XXconstXX"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_52(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("CONST"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_53(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value >= MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_54(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(None)
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_55(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"XXkindXX": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_56(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"KIND": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_57(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "XXconstXX", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_58(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "CONST", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_59(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "XXsignXX": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_60(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "SIGN": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_61(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "XXvalueXX": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_62(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "VALUE": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_63(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = None
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_64(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if (match.group("count") is None) and False else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_65(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if (match.group("count") is None) or True else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_66(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 2 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_67(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group(None) is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_68(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("XXcountXX") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_69(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("COUNT") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_70(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is not None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_71(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(None)
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_72(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group(None))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_73(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("XXcountXX"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_74(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("COUNT"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_75(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = None
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_76(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(None)
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_77(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group(None))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_78(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("XXsidesXX"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_79(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("SIDES"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_80(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_81(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 2 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_82(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 < count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_83(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count < MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_84(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(None)
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_85(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_86(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES < sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_87(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides < MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_88(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(None)

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_89(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = ""
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_90(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = None
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_91(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = True
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_92(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group(None) is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_93(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("XXmodeXX") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_94(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("MODE") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_95(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_96(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = None
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_97(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(None)
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_98(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group(None))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_99(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("XXkeepXX"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_100(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("KEEP"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_101(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_102(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 2 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_103(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 < keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_104(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep < count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_105(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError(None)
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_106(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("XXKeep must be between 1 and the dice countXX")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_107(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_108(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("KEEP MUST BE BETWEEN 1 AND THE DICE COUNT")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_109(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = None
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_110(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group(None) == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_111(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("XXmodeXX") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_112(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("MODE") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_113(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") != "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_114(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "XXklXX"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_115(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "KL"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_116(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "XXkindXX": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_117(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "KIND": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_118(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "XXdiceXX",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_119(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "DICE",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_120(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "XXsignXX": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_121(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "SIGN": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_122(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "XXcountXX": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_123(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "COUNT": count,
        "sides": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_124(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "XXsidesXX": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_125(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "SIDES": sides,
        "keep": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_126(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "XXkeepXX": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_127(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "KEEP": keep,
        "lowest": lowest,
    }


def x__check_term__mutmut_128(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "XXlowestXX": lowest,
    }


def x__check_term__mutmut_129(sign: str, match: re.Match[str]) -> dict[str, Any]:
    if match.group("word") is not None:
        return {
            "kind": "dice",
            "sign": sign,
            "count": 2,
            "sides": 20,
            "keep": 1,
            "lowest": match.group("word") == "dis",
        }

    if match.group("ability") is not None:
        return {"kind": "ability", "sign": sign, "ability": match.group("ability").upper()}

    if match.group("sides") is None:
        value = int(match.group("const"))
        if value > MAX_CONSTANT:
            raise ToolError(f"Constants must be 0-{MAX_CONSTANT}")
        return {"kind": "const", "sign": sign, "value": value}

    count = 1 if match.group("count") is None else int(match.group("count"))
    sides = int(match.group("sides"))
    if not 1 <= count <= MAX_DICE_PER_TERM:
        raise ToolError(f"Dice count must be 1-{MAX_DICE_PER_TERM}")
    if not MIN_SIDES <= sides <= MAX_SIDES:
        raise ToolError(f"Dice sides must be {MIN_SIDES}-{MAX_SIDES}")

    keep = None
    lowest = False
    if match.group("mode") is not None:
        keep = int(match.group("keep"))
        if not 1 <= keep <= count:
            raise ToolError("Keep must be between 1 and the dice count")
        lowest = match.group("mode") == "kl"
    return {
        "kind": "dice",
        "sign": sign,
        "count": count,
        "sides": sides,
        "keep": keep,
        "LOWEST": lowest,
    }

mutants_x__check_term__mutmut['_mutmut_orig'] = x__check_term__mutmut_orig # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_1'] = x__check_term__mutmut_1 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_2'] = x__check_term__mutmut_2 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_3'] = x__check_term__mutmut_3 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_4'] = x__check_term__mutmut_4 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_5'] = x__check_term__mutmut_5 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_6'] = x__check_term__mutmut_6 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_7'] = x__check_term__mutmut_7 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_8'] = x__check_term__mutmut_8 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_9'] = x__check_term__mutmut_9 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_10'] = x__check_term__mutmut_10 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_11'] = x__check_term__mutmut_11 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_12'] = x__check_term__mutmut_12 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_13'] = x__check_term__mutmut_13 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_14'] = x__check_term__mutmut_14 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_15'] = x__check_term__mutmut_15 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_16'] = x__check_term__mutmut_16 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_17'] = x__check_term__mutmut_17 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_18'] = x__check_term__mutmut_18 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_19'] = x__check_term__mutmut_19 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_20'] = x__check_term__mutmut_20 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_21'] = x__check_term__mutmut_21 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_22'] = x__check_term__mutmut_22 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_23'] = x__check_term__mutmut_23 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_24'] = x__check_term__mutmut_24 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_25'] = x__check_term__mutmut_25 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_26'] = x__check_term__mutmut_26 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_27'] = x__check_term__mutmut_27 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_28'] = x__check_term__mutmut_28 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_29'] = x__check_term__mutmut_29 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_30'] = x__check_term__mutmut_30 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_31'] = x__check_term__mutmut_31 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_32'] = x__check_term__mutmut_32 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_33'] = x__check_term__mutmut_33 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_34'] = x__check_term__mutmut_34 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_35'] = x__check_term__mutmut_35 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_36'] = x__check_term__mutmut_36 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_37'] = x__check_term__mutmut_37 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_38'] = x__check_term__mutmut_38 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_39'] = x__check_term__mutmut_39 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_40'] = x__check_term__mutmut_40 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_41'] = x__check_term__mutmut_41 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_42'] = x__check_term__mutmut_42 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_43'] = x__check_term__mutmut_43 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_44'] = x__check_term__mutmut_44 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_45'] = x__check_term__mutmut_45 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_46'] = x__check_term__mutmut_46 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_47'] = x__check_term__mutmut_47 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_48'] = x__check_term__mutmut_48 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_49'] = x__check_term__mutmut_49 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_50'] = x__check_term__mutmut_50 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_51'] = x__check_term__mutmut_51 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_52'] = x__check_term__mutmut_52 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_53'] = x__check_term__mutmut_53 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_54'] = x__check_term__mutmut_54 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_55'] = x__check_term__mutmut_55 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_56'] = x__check_term__mutmut_56 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_57'] = x__check_term__mutmut_57 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_58'] = x__check_term__mutmut_58 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_59'] = x__check_term__mutmut_59 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_60'] = x__check_term__mutmut_60 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_61'] = x__check_term__mutmut_61 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_62'] = x__check_term__mutmut_62 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_63'] = x__check_term__mutmut_63 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_64'] = x__check_term__mutmut_64 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_65'] = x__check_term__mutmut_65 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_66'] = x__check_term__mutmut_66 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_67'] = x__check_term__mutmut_67 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_68'] = x__check_term__mutmut_68 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_69'] = x__check_term__mutmut_69 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_70'] = x__check_term__mutmut_70 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_71'] = x__check_term__mutmut_71 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_72'] = x__check_term__mutmut_72 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_73'] = x__check_term__mutmut_73 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_74'] = x__check_term__mutmut_74 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_75'] = x__check_term__mutmut_75 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_76'] = x__check_term__mutmut_76 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_77'] = x__check_term__mutmut_77 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_78'] = x__check_term__mutmut_78 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_79'] = x__check_term__mutmut_79 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_80'] = x__check_term__mutmut_80 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_81'] = x__check_term__mutmut_81 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_82'] = x__check_term__mutmut_82 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_83'] = x__check_term__mutmut_83 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_84'] = x__check_term__mutmut_84 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_85'] = x__check_term__mutmut_85 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_86'] = x__check_term__mutmut_86 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_87'] = x__check_term__mutmut_87 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_88'] = x__check_term__mutmut_88 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_89'] = x__check_term__mutmut_89 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_90'] = x__check_term__mutmut_90 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_91'] = x__check_term__mutmut_91 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_92'] = x__check_term__mutmut_92 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_93'] = x__check_term__mutmut_93 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_94'] = x__check_term__mutmut_94 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_95'] = x__check_term__mutmut_95 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_96'] = x__check_term__mutmut_96 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_97'] = x__check_term__mutmut_97 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_98'] = x__check_term__mutmut_98 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_99'] = x__check_term__mutmut_99 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_100'] = x__check_term__mutmut_100 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_101'] = x__check_term__mutmut_101 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_102'] = x__check_term__mutmut_102 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_103'] = x__check_term__mutmut_103 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_104'] = x__check_term__mutmut_104 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_105'] = x__check_term__mutmut_105 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_106'] = x__check_term__mutmut_106 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_107'] = x__check_term__mutmut_107 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_108'] = x__check_term__mutmut_108 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_109'] = x__check_term__mutmut_109 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_110'] = x__check_term__mutmut_110 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_111'] = x__check_term__mutmut_111 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_112'] = x__check_term__mutmut_112 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_113'] = x__check_term__mutmut_113 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_114'] = x__check_term__mutmut_114 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_115'] = x__check_term__mutmut_115 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_116'] = x__check_term__mutmut_116 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_117'] = x__check_term__mutmut_117 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_118'] = x__check_term__mutmut_118 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_119'] = x__check_term__mutmut_119 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_120'] = x__check_term__mutmut_120 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_121'] = x__check_term__mutmut_121 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_122'] = x__check_term__mutmut_122 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_123'] = x__check_term__mutmut_123 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_124'] = x__check_term__mutmut_124 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_125'] = x__check_term__mutmut_125 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_126'] = x__check_term__mutmut_126 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_127'] = x__check_term__mutmut_127 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_128'] = x__check_term__mutmut_128 # type: ignore # mutmut generated
mutants_x__check_term__mutmut['x__check_term__mutmut_129'] = x__check_term__mutmut_129 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__roll_term__mutmut)
def _roll_term(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_orig(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_1(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["XXkindXX"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_2(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["KIND"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_3(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] != "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_4(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "XXabilityXX":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_5(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ABILITY":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_6(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = None
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_7(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["XXabilityXX"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_8(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ABILITY"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_9(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = None
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_10(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(None, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_11(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, None)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_12(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_13(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, )
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_14(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 1)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_15(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "XXsignXX": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_16(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "SIGN": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_17(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["XXsignXX"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_18(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["SIGN"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_19(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "XXabilityXX": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_20(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ABILITY": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_21(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "XXmodifierXX": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_22(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "MODIFIER": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_23(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "XXvalueXX": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_24(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "VALUE": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_25(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["XXkindXX"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_26(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["KIND"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_27(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] != "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_28(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "XXconstXX":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_29(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "CONST":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_30(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = None
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_31(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["XXvalueXX"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_32(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["VALUE"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_33(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(None), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_34(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "XXsignXX": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_35(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "SIGN": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_36(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["XXsignXX"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_37(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["SIGN"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_38(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "XXconstantXX": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_39(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "CONSTANT": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_40(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "XXvalueXX": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_41(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "VALUE": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_42(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = None
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_43(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["XXcountXX"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_44(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["COUNT"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_45(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = None
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_46(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(None, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_47(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, None) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_48(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_49(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, ) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_50(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(2, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_51(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["XXsidesXX"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_52(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["SIDES"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_53(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(None)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_54(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["XXkeepXX"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_55(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["KEEP"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_56(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is not None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_57(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = None
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_58(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(None)
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_59(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(None))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_60(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = None
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_61(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            None,
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_62(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=None,
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_63(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_64(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_65(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(None),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_66(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: None,
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_67(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if (spec["lowest"]) and False else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_68(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if (spec["lowest"]) or True else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_69(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["XXlowestXX"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_70(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["LOWEST"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_71(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else +rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_72(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = None

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_73(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(None)

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_74(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["XXkeepXX"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_75(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["KEEP"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_76(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = None
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_77(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if (i in kept_idx) and False else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_78(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if (i in kept_idx) or True else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_79(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(None) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_80(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i not in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_81(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(None)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_82(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = None
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_83(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(None) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_84(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i not in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_85(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = None
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_86(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(None)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_87(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(None)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_88(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{'XX, XX'.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_89(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "XXsignXX": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_90(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "SIGN": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_91(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["XXsignXX"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_92(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["SIGN"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_93(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "XXcountXX": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_94(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "COUNT": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_95(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "XXsidesXX": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_96(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "SIDES": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_97(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["XXsidesXX"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_98(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["SIDES"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_99(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "XXkeepXX": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_100(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "KEEP": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_101(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["XXkeepXX"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_102(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["KEEP"],
        "rolls": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_103(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "XXrollsXX": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_104(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "ROLLS": rolls,
        "kept": kept,
        "value": value,
    }


def x__roll_term__mutmut_105(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "XXkeptXX": kept,
        "value": value,
    }


def x__roll_term__mutmut_106(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "KEPT": kept,
        "value": value,
    }


def x__roll_term__mutmut_107(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "XXvalueXX": value,
    }


def x__roll_term__mutmut_108(spec: dict[str, Any], rng: Any, mods: dict[str, int]) -> tuple[str, dict[str, Any]]:
    """Roll one validated term. Returns (text fragment, meta dict with 'value')."""
    if spec["kind"] == "ability":
        name = spec["ability"]
        modifier = mods.get(name, 0)
        return f"{name}({modifier:+d})", {
            "sign": spec["sign"],
            "ability": name,
            "modifier": modifier,
            "value": modifier,
        }

    if spec["kind"] == "const":
        value = spec["value"]
        return str(value), {
            "sign": spec["sign"],
            "constant": value,
            "value": value,
        }

    count = spec["count"]
    rolls = [rng.randint(1, spec["sides"]) for _ in range(count)]
    if spec["keep"] is None:
        kept_idx = set(range(count))
    else:
        ranked = sorted(
            range(count),
            key=lambda i: (rolls[i] if spec["lowest"] else -rolls[i], i),
        )
        kept_idx = set(ranked[: spec["keep"]])

    shown = [str(r) if i in kept_idx else f"({r})" for i, r in enumerate(rolls)]
    kept = [r for i, r in enumerate(rolls) if i in kept_idx]
    value = sum(kept)
    return f"[{', '.join(shown)}]", {
        "sign": spec["sign"],
        "count": count,
        "sides": spec["sides"],
        "keep": spec["keep"],
        "rolls": rolls,
        "kept": kept,
        "VALUE": value,
    }

mutants_x__roll_term__mutmut['_mutmut_orig'] = x__roll_term__mutmut_orig # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_1'] = x__roll_term__mutmut_1 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_2'] = x__roll_term__mutmut_2 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_3'] = x__roll_term__mutmut_3 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_4'] = x__roll_term__mutmut_4 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_5'] = x__roll_term__mutmut_5 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_6'] = x__roll_term__mutmut_6 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_7'] = x__roll_term__mutmut_7 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_8'] = x__roll_term__mutmut_8 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_9'] = x__roll_term__mutmut_9 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_10'] = x__roll_term__mutmut_10 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_11'] = x__roll_term__mutmut_11 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_12'] = x__roll_term__mutmut_12 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_13'] = x__roll_term__mutmut_13 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_14'] = x__roll_term__mutmut_14 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_15'] = x__roll_term__mutmut_15 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_16'] = x__roll_term__mutmut_16 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_17'] = x__roll_term__mutmut_17 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_18'] = x__roll_term__mutmut_18 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_19'] = x__roll_term__mutmut_19 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_20'] = x__roll_term__mutmut_20 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_21'] = x__roll_term__mutmut_21 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_22'] = x__roll_term__mutmut_22 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_23'] = x__roll_term__mutmut_23 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_24'] = x__roll_term__mutmut_24 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_25'] = x__roll_term__mutmut_25 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_26'] = x__roll_term__mutmut_26 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_27'] = x__roll_term__mutmut_27 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_28'] = x__roll_term__mutmut_28 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_29'] = x__roll_term__mutmut_29 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_30'] = x__roll_term__mutmut_30 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_31'] = x__roll_term__mutmut_31 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_32'] = x__roll_term__mutmut_32 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_33'] = x__roll_term__mutmut_33 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_34'] = x__roll_term__mutmut_34 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_35'] = x__roll_term__mutmut_35 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_36'] = x__roll_term__mutmut_36 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_37'] = x__roll_term__mutmut_37 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_38'] = x__roll_term__mutmut_38 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_39'] = x__roll_term__mutmut_39 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_40'] = x__roll_term__mutmut_40 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_41'] = x__roll_term__mutmut_41 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_42'] = x__roll_term__mutmut_42 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_43'] = x__roll_term__mutmut_43 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_44'] = x__roll_term__mutmut_44 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_45'] = x__roll_term__mutmut_45 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_46'] = x__roll_term__mutmut_46 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_47'] = x__roll_term__mutmut_47 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_48'] = x__roll_term__mutmut_48 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_49'] = x__roll_term__mutmut_49 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_50'] = x__roll_term__mutmut_50 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_51'] = x__roll_term__mutmut_51 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_52'] = x__roll_term__mutmut_52 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_53'] = x__roll_term__mutmut_53 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_54'] = x__roll_term__mutmut_54 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_55'] = x__roll_term__mutmut_55 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_56'] = x__roll_term__mutmut_56 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_57'] = x__roll_term__mutmut_57 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_58'] = x__roll_term__mutmut_58 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_59'] = x__roll_term__mutmut_59 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_60'] = x__roll_term__mutmut_60 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_61'] = x__roll_term__mutmut_61 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_62'] = x__roll_term__mutmut_62 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_63'] = x__roll_term__mutmut_63 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_64'] = x__roll_term__mutmut_64 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_65'] = x__roll_term__mutmut_65 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_66'] = x__roll_term__mutmut_66 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_67'] = x__roll_term__mutmut_67 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_68'] = x__roll_term__mutmut_68 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_69'] = x__roll_term__mutmut_69 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_70'] = x__roll_term__mutmut_70 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_71'] = x__roll_term__mutmut_71 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_72'] = x__roll_term__mutmut_72 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_73'] = x__roll_term__mutmut_73 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_74'] = x__roll_term__mutmut_74 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_75'] = x__roll_term__mutmut_75 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_76'] = x__roll_term__mutmut_76 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_77'] = x__roll_term__mutmut_77 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_78'] = x__roll_term__mutmut_78 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_79'] = x__roll_term__mutmut_79 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_80'] = x__roll_term__mutmut_80 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_81'] = x__roll_term__mutmut_81 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_82'] = x__roll_term__mutmut_82 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_83'] = x__roll_term__mutmut_83 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_84'] = x__roll_term__mutmut_84 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_85'] = x__roll_term__mutmut_85 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_86'] = x__roll_term__mutmut_86 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_87'] = x__roll_term__mutmut_87 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_88'] = x__roll_term__mutmut_88 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_89'] = x__roll_term__mutmut_89 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_90'] = x__roll_term__mutmut_90 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_91'] = x__roll_term__mutmut_91 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_92'] = x__roll_term__mutmut_92 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_93'] = x__roll_term__mutmut_93 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_94'] = x__roll_term__mutmut_94 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_95'] = x__roll_term__mutmut_95 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_96'] = x__roll_term__mutmut_96 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_97'] = x__roll_term__mutmut_97 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_98'] = x__roll_term__mutmut_98 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_99'] = x__roll_term__mutmut_99 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_100'] = x__roll_term__mutmut_100 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_101'] = x__roll_term__mutmut_101 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_102'] = x__roll_term__mutmut_102 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_103'] = x__roll_term__mutmut_103 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_104'] = x__roll_term__mutmut_104 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_105'] = x__roll_term__mutmut_105 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_106'] = x__roll_term__mutmut_106 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_107'] = x__roll_term__mutmut_107 # type: ignore # mutmut generated
mutants_x__roll_term__mutmut['x__roll_term__mutmut_108'] = x__roll_term__mutmut_108 # type: ignore # mutmut generated
