# intelligence/monster_blocks.py
"""
Pure stat-block renderer for the /monster lookup (SPEC-0018 WP-5; ADR-0012, PAT-ARCH-011).

render_stat_block() turns one Creature into plain text: no I/O, no logging, no store.
Lines are omitted when empty; text from the catalog is never truncated or reworded.
find_creature() matches a typed name against the catalog (SPEC-0018 WP-6; REQ-0031).
"""

import difflib
import re

from app.intelligence.tools import ToolError
from app.reference.creatures import Creature, StatEntry

_ABILITIES = ("strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma")
_SPEED_ORDER = ("walk", "burrow", "climb", "fly", "swim")
_CR_FRACTIONS = {0.125: "1/8", 0.25: "1/4", 0.5: "1/2"}
_EDITION_YEAR = {"5e": "2014", "5.5e": "2024"}
_EDITION_TOKEN = {"2014": "5e", "2024": "5.5e"}
_LIST_LIMIT = 5
_SUGGEST_LIMIT = 3
_SUGGEST_CUTOFF = 0.8
_SECTIONS = (
    ("traits", "Traits"),
    ("actions", "Actions"),
    ("bonus_actions", "Bonus Actions"),
    ("reactions", "Reactions"),
    ("legendary_actions", "Legendary Actions"),
)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_render_stat_block__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_render_stat_block__mutmut)
def render_stat_block(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_orig(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_1(creature: Creature) -> str:
    lines = None
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_2(creature: Creature) -> str:
    lines = [_title(None)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_3(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = None
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_4(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(None)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_5(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = "XX XX".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_6(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = None
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_7(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(None)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_8(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = "XX, XX".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_9(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(None)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_10(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_11(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(None)
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_12(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(None, creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_13(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", None))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_14(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_15(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", ))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_16(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_17(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(None)
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_18(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(None, creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_19(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", None))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_20(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_21(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", ))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_22(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = None
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_23(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(None, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_24(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, None) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_25(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(_SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_26(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, ) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_27(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value >= 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_28(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 1
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_29(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append(None)
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_30(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " - ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_31(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("XXSpeed XX" + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_32(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_33(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("SPEED " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_34(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(None))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_35(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + "XX, XX".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_36(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(None)
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_37(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(None))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_38(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = None
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_39(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:4].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_40(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(None, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_41(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, None)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_42(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(_ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_43(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, )
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_44(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append(None)
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_45(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " - ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_46(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("XXSaving Throws XX" + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_47(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("saving throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_48(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("SAVING THROWS " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_49(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(None))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_50(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + "XX, XX".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_51(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = None
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_52(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(None)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_53(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(None, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_54(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, None)
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_55(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_56(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, )
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_57(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append(None)
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_58(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " - ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_59(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("XXSkills XX" + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_60(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_61(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("SKILLS " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_62(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(None))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_63(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + "XX, XX".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_64(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("XXDamage VulnerabilitiesXX", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_65(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("damage vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_66(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("DAMAGE VULNERABILITIES", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_67(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("XXDamage ResistancesXX", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_68(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("damage resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_69(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("DAMAGE RESISTANCES", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_70(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("XXDamage ImmunitiesXX", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_71(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("damage immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_72(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("DAMAGE IMMUNITIES", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_73(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("XXCondition ImmunitiesXX", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_74(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("condition immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_75(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("CONDITION IMMUNITIES", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_76(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(None)
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_77(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = None
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_78(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(None, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_79(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, None) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_80(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_81(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_82(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value >= 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_83(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 1]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_84(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_85(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(None)
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_86(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append(None)
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_87(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " - ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_88(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("XXSenses XX" + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_89(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_90(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("SENSES " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_91(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(None))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_92(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + "XX, XX".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_93(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(None)
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_94(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages and '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_95(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or 'XX—XX'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_96(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(None)
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_97(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(None))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_98(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = None
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_99(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(None, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_100(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, None)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_101(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_102(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, )
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_103(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append(None)
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_104(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("XXXX")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_105(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(None)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_106(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(None)
    return "\n".join(lines)


def x_render_stat_block__mutmut_107(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(None) for entry in entries)
    return "\n".join(lines)


def x_render_stat_block__mutmut_108(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "\n".join(None)


def x_render_stat_block__mutmut_109(creature: Creature) -> str:
    lines = [_title(creature)]
    kind = " ".join(part for part in (creature.size, creature.type) if part)
    kind_line = ", ".join(part for part in (kind, creature.alignment) if part)
    if kind_line:
        lines.append(kind_line)
    if creature.armor_class is not None:
        lines.append(_with_detail(f"AC {creature.armor_class}", creature.armor_detail))
    if creature.hit_points is not None:
        lines.append(_with_detail(f"HP {creature.hit_points}", creature.hit_dice))
    speeds = [
        f"{key} {value} ft." for key, value in _in_order(creature.speed, _SPEED_ORDER) if value > 0
    ]
    if speeds:
        lines.append("Speed " + ", ".join(speeds))
    lines.append(_ability_line(creature))
    saves = [
        f"{key[:3].capitalize()} {value:+d}"
        for key, value in _in_order(creature.saving_throws, _ABILITIES)
    ]
    if saves:
        lines.append("Saving Throws " + ", ".join(saves))
    skills = [
        f"{_skill_name(key)} {value:+d}" for key, value in _in_order(creature.skill_bonuses, ())
    ]
    if skills:
        lines.append("Skills " + ", ".join(skills))
    for label, value in (
        ("Damage Vulnerabilities", creature.damage_vulnerabilities),
        ("Damage Resistances", creature.damage_resistances),
        ("Damage Immunities", creature.damage_immunities),
        ("Condition Immunities", creature.condition_immunities),
    ):
        if value:
            lines.append(f"{label} {value}")
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    if senses:
        lines.append("Senses " + ", ".join(senses))
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return "XX\nXX".join(lines)

mutants_x_render_stat_block__mutmut['_mutmut_orig'] = x_render_stat_block__mutmut_orig # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_1'] = x_render_stat_block__mutmut_1 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_2'] = x_render_stat_block__mutmut_2 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_3'] = x_render_stat_block__mutmut_3 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_4'] = x_render_stat_block__mutmut_4 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_5'] = x_render_stat_block__mutmut_5 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_6'] = x_render_stat_block__mutmut_6 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_7'] = x_render_stat_block__mutmut_7 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_8'] = x_render_stat_block__mutmut_8 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_9'] = x_render_stat_block__mutmut_9 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_10'] = x_render_stat_block__mutmut_10 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_11'] = x_render_stat_block__mutmut_11 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_12'] = x_render_stat_block__mutmut_12 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_13'] = x_render_stat_block__mutmut_13 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_14'] = x_render_stat_block__mutmut_14 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_15'] = x_render_stat_block__mutmut_15 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_16'] = x_render_stat_block__mutmut_16 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_17'] = x_render_stat_block__mutmut_17 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_18'] = x_render_stat_block__mutmut_18 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_19'] = x_render_stat_block__mutmut_19 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_20'] = x_render_stat_block__mutmut_20 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_21'] = x_render_stat_block__mutmut_21 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_22'] = x_render_stat_block__mutmut_22 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_23'] = x_render_stat_block__mutmut_23 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_24'] = x_render_stat_block__mutmut_24 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_25'] = x_render_stat_block__mutmut_25 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_26'] = x_render_stat_block__mutmut_26 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_27'] = x_render_stat_block__mutmut_27 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_28'] = x_render_stat_block__mutmut_28 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_29'] = x_render_stat_block__mutmut_29 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_30'] = x_render_stat_block__mutmut_30 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_31'] = x_render_stat_block__mutmut_31 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_32'] = x_render_stat_block__mutmut_32 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_33'] = x_render_stat_block__mutmut_33 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_34'] = x_render_stat_block__mutmut_34 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_35'] = x_render_stat_block__mutmut_35 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_36'] = x_render_stat_block__mutmut_36 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_37'] = x_render_stat_block__mutmut_37 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_38'] = x_render_stat_block__mutmut_38 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_39'] = x_render_stat_block__mutmut_39 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_40'] = x_render_stat_block__mutmut_40 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_41'] = x_render_stat_block__mutmut_41 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_42'] = x_render_stat_block__mutmut_42 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_43'] = x_render_stat_block__mutmut_43 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_44'] = x_render_stat_block__mutmut_44 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_45'] = x_render_stat_block__mutmut_45 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_46'] = x_render_stat_block__mutmut_46 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_47'] = x_render_stat_block__mutmut_47 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_48'] = x_render_stat_block__mutmut_48 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_49'] = x_render_stat_block__mutmut_49 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_50'] = x_render_stat_block__mutmut_50 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_51'] = x_render_stat_block__mutmut_51 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_52'] = x_render_stat_block__mutmut_52 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_53'] = x_render_stat_block__mutmut_53 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_54'] = x_render_stat_block__mutmut_54 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_55'] = x_render_stat_block__mutmut_55 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_56'] = x_render_stat_block__mutmut_56 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_57'] = x_render_stat_block__mutmut_57 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_58'] = x_render_stat_block__mutmut_58 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_59'] = x_render_stat_block__mutmut_59 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_60'] = x_render_stat_block__mutmut_60 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_61'] = x_render_stat_block__mutmut_61 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_62'] = x_render_stat_block__mutmut_62 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_63'] = x_render_stat_block__mutmut_63 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_64'] = x_render_stat_block__mutmut_64 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_65'] = x_render_stat_block__mutmut_65 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_66'] = x_render_stat_block__mutmut_66 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_67'] = x_render_stat_block__mutmut_67 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_68'] = x_render_stat_block__mutmut_68 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_69'] = x_render_stat_block__mutmut_69 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_70'] = x_render_stat_block__mutmut_70 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_71'] = x_render_stat_block__mutmut_71 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_72'] = x_render_stat_block__mutmut_72 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_73'] = x_render_stat_block__mutmut_73 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_74'] = x_render_stat_block__mutmut_74 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_75'] = x_render_stat_block__mutmut_75 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_76'] = x_render_stat_block__mutmut_76 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_77'] = x_render_stat_block__mutmut_77 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_78'] = x_render_stat_block__mutmut_78 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_79'] = x_render_stat_block__mutmut_79 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_80'] = x_render_stat_block__mutmut_80 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_81'] = x_render_stat_block__mutmut_81 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_82'] = x_render_stat_block__mutmut_82 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_83'] = x_render_stat_block__mutmut_83 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_84'] = x_render_stat_block__mutmut_84 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_85'] = x_render_stat_block__mutmut_85 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_86'] = x_render_stat_block__mutmut_86 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_87'] = x_render_stat_block__mutmut_87 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_88'] = x_render_stat_block__mutmut_88 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_89'] = x_render_stat_block__mutmut_89 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_90'] = x_render_stat_block__mutmut_90 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_91'] = x_render_stat_block__mutmut_91 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_92'] = x_render_stat_block__mutmut_92 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_93'] = x_render_stat_block__mutmut_93 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_94'] = x_render_stat_block__mutmut_94 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_95'] = x_render_stat_block__mutmut_95 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_96'] = x_render_stat_block__mutmut_96 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_97'] = x_render_stat_block__mutmut_97 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_98'] = x_render_stat_block__mutmut_98 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_99'] = x_render_stat_block__mutmut_99 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_100'] = x_render_stat_block__mutmut_100 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_101'] = x_render_stat_block__mutmut_101 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_102'] = x_render_stat_block__mutmut_102 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_103'] = x_render_stat_block__mutmut_103 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_104'] = x_render_stat_block__mutmut_104 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_105'] = x_render_stat_block__mutmut_105 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_106'] = x_render_stat_block__mutmut_106 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_107'] = x_render_stat_block__mutmut_107 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_108'] = x_render_stat_block__mutmut_108 # type: ignore # mutmut generated
mutants_x_render_stat_block__mutmut['x_render_stat_block__mutmut_109'] = x_render_stat_block__mutmut_109 # type: ignore # mutmut generated
mutants_x__title__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__title__mutmut)
def _title(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition or "")
    return f"{creature.name} ({year})" if year else creature.name


def x__title__mutmut_orig(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition or "")
    return f"{creature.name} ({year})" if year else creature.name


def x__title__mutmut_1(creature: Creature) -> str:
    year = None
    return f"{creature.name} ({year})" if year else creature.name


def x__title__mutmut_2(creature: Creature) -> str:
    year = _EDITION_YEAR.get(None)
    return f"{creature.name} ({year})" if year else creature.name


def x__title__mutmut_3(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition and "")
    return f"{creature.name} ({year})" if year else creature.name


def x__title__mutmut_4(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition or "XXXX")
    return f"{creature.name} ({year})" if year else creature.name


def x__title__mutmut_5(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition or "")
    return f"{creature.name} ({year})" if (year) and False else creature.name


def x__title__mutmut_6(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition or "")
    return f"{creature.name} ({year})" if (year) or True else creature.name

mutants_x__title__mutmut['_mutmut_orig'] = x__title__mutmut_orig # type: ignore # mutmut generated
mutants_x__title__mutmut['x__title__mutmut_1'] = x__title__mutmut_1 # type: ignore # mutmut generated
mutants_x__title__mutmut['x__title__mutmut_2'] = x__title__mutmut_2 # type: ignore # mutmut generated
mutants_x__title__mutmut['x__title__mutmut_3'] = x__title__mutmut_3 # type: ignore # mutmut generated
mutants_x__title__mutmut['x__title__mutmut_4'] = x__title__mutmut_4 # type: ignore # mutmut generated
mutants_x__title__mutmut['x__title__mutmut_5'] = x__title__mutmut_5 # type: ignore # mutmut generated
mutants_x__title__mutmut['x__title__mutmut_6'] = x__title__mutmut_6 # type: ignore # mutmut generated
mutants_x__with_detail__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__with_detail__mutmut)
def _with_detail(text: str, detail: str) -> str:
    return f"{text} ({detail})" if detail else text


def x__with_detail__mutmut_orig(text: str, detail: str) -> str:
    return f"{text} ({detail})" if detail else text


def x__with_detail__mutmut_1(text: str, detail: str) -> str:
    return f"{text} ({detail})" if (detail) and False else text


def x__with_detail__mutmut_2(text: str, detail: str) -> str:
    return f"{text} ({detail})" if (detail) or True else text

mutants_x__with_detail__mutmut['_mutmut_orig'] = x__with_detail__mutmut_orig # type: ignore # mutmut generated
mutants_x__with_detail__mutmut['x__with_detail__mutmut_1'] = x__with_detail__mutmut_1 # type: ignore # mutmut generated
mutants_x__with_detail__mutmut['x__with_detail__mutmut_2'] = x__with_detail__mutmut_2 # type: ignore # mutmut generated
mutants_x__in_order__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__in_order__mutmut)
def _in_order(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def x__in_order__mutmut_orig(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def x__in_order__mutmut_1(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = None
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def x__in_order__mutmut_2(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(None)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def x__in_order__mutmut_3(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(None, key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def x__in_order__mutmut_4(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=None)


def x__in_order__mutmut_5(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def x__in_order__mutmut_6(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), )


def x__in_order__mutmut_7(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: None)


def x__in_order__mutmut_8(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(None, len(rank)), item[0]))


def x__in_order__mutmut_9(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], None), item[0]))


def x__in_order__mutmut_10(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(len(rank)), item[0]))


def x__in_order__mutmut_11(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], ), item[0]))


def x__in_order__mutmut_12(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[1], len(rank)), item[0]))


def x__in_order__mutmut_13(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], len(rank)), item[1]))

mutants_x__in_order__mutmut['_mutmut_orig'] = x__in_order__mutmut_orig # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_1'] = x__in_order__mutmut_1 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_2'] = x__in_order__mutmut_2 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_3'] = x__in_order__mutmut_3 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_4'] = x__in_order__mutmut_4 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_5'] = x__in_order__mutmut_5 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_6'] = x__in_order__mutmut_6 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_7'] = x__in_order__mutmut_7 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_8'] = x__in_order__mutmut_8 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_9'] = x__in_order__mutmut_9 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_10'] = x__in_order__mutmut_10 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_11'] = x__in_order__mutmut_11 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_12'] = x__in_order__mutmut_12 # type: ignore # mutmut generated
mutants_x__in_order__mutmut['x__in_order__mutmut_13'] = x__in_order__mutmut_13 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__skill_name__mutmut)
def _skill_name(key: str) -> str:
    return " ".join("of" if word == "of" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_orig(key: str) -> str:
    return " ".join("of" if word == "of" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_1(key: str) -> str:
    return " ".join(None)


def x__skill_name__mutmut_2(key: str) -> str:
    return "XX XX".join("of" if word == "of" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_3(key: str) -> str:
    return " ".join("of" if (word == "of") and False else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_4(key: str) -> str:
    return " ".join("of" if (word == "of") or True else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_5(key: str) -> str:
    return " ".join("XXofXX" if word == "of" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_6(key: str) -> str:
    return " ".join("OF" if word == "of" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_7(key: str) -> str:
    return " ".join("of" if word != "of" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_8(key: str) -> str:
    return " ".join("of" if word == "XXofXX" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_9(key: str) -> str:
    return " ".join("of" if word == "OF" else word.capitalize() for word in key.split("_"))


def x__skill_name__mutmut_10(key: str) -> str:
    return " ".join("of" if word == "of" else word.capitalize() for word in key.split(None))


def x__skill_name__mutmut_11(key: str) -> str:
    return " ".join("of" if word == "of" else word.capitalize() for word in key.split("XX_XX"))

mutants_x__skill_name__mutmut['_mutmut_orig'] = x__skill_name__mutmut_orig # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_1'] = x__skill_name__mutmut_1 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_2'] = x__skill_name__mutmut_2 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_3'] = x__skill_name__mutmut_3 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_4'] = x__skill_name__mutmut_4 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_5'] = x__skill_name__mutmut_5 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_6'] = x__skill_name__mutmut_6 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_7'] = x__skill_name__mutmut_7 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_8'] = x__skill_name__mutmut_8 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_9'] = x__skill_name__mutmut_9 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_10'] = x__skill_name__mutmut_10 # type: ignore # mutmut generated
mutants_x__skill_name__mutmut['x__skill_name__mutmut_11'] = x__skill_name__mutmut_11 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__ability_line__mutmut)
def _ability_line(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_orig(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_1(creature: Creature) -> str:
    scores = None
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_2(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = None
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_3(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = None
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_4(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(None, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_5(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, None)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_6(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_7(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, )
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_8(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = None
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_9(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) / 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_10(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score + 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_11(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 11) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_12(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 3
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_13(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(None)
    return " ".join(parts)


def x__ability_line__mutmut_14(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].lower()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_15(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:4].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def x__ability_line__mutmut_16(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(None)


def x__ability_line__mutmut_17(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return "XX XX".join(parts)

mutants_x__ability_line__mutmut['_mutmut_orig'] = x__ability_line__mutmut_orig # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_1'] = x__ability_line__mutmut_1 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_2'] = x__ability_line__mutmut_2 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_3'] = x__ability_line__mutmut_3 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_4'] = x__ability_line__mutmut_4 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_5'] = x__ability_line__mutmut_5 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_6'] = x__ability_line__mutmut_6 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_7'] = x__ability_line__mutmut_7 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_8'] = x__ability_line__mutmut_8 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_9'] = x__ability_line__mutmut_9 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_10'] = x__ability_line__mutmut_10 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_11'] = x__ability_line__mutmut_11 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_12'] = x__ability_line__mutmut_12 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_13'] = x__ability_line__mutmut_13 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_14'] = x__ability_line__mutmut_14 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_15'] = x__ability_line__mutmut_15 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_16'] = x__ability_line__mutmut_16 # type: ignore # mutmut generated
mutants_x__ability_line__mutmut['x__ability_line__mutmut_17'] = x__ability_line__mutmut_17 # type: ignore # mutmut generated
mutants_x__challenge_line__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__challenge_line__mutmut)
def _challenge_line(creature: Creature) -> str:
    text = f"CR {_cr_text(creature.cr)}"
    if creature.experience_points is not None:
        text += f" (XP {creature.experience_points:,})"
    return text


def x__challenge_line__mutmut_orig(creature: Creature) -> str:
    text = f"CR {_cr_text(creature.cr)}"
    if creature.experience_points is not None:
        text += f" (XP {creature.experience_points:,})"
    return text


def x__challenge_line__mutmut_1(creature: Creature) -> str:
    text = None
    if creature.experience_points is not None:
        text += f" (XP {creature.experience_points:,})"
    return text


def x__challenge_line__mutmut_2(creature: Creature) -> str:
    text = f"CR {_cr_text(None)}"
    if creature.experience_points is not None:
        text += f" (XP {creature.experience_points:,})"
    return text


def x__challenge_line__mutmut_3(creature: Creature) -> str:
    text = f"CR {_cr_text(creature.cr)}"
    if creature.experience_points is None:
        text += f" (XP {creature.experience_points:,})"
    return text


def x__challenge_line__mutmut_4(creature: Creature) -> str:
    text = f"CR {_cr_text(creature.cr)}"
    if creature.experience_points is not None:
        text = f" (XP {creature.experience_points:,})"
    return text


def x__challenge_line__mutmut_5(creature: Creature) -> str:
    text = f"CR {_cr_text(creature.cr)}"
    if creature.experience_points is not None:
        text -= f" (XP {creature.experience_points:,})"
    return text

mutants_x__challenge_line__mutmut['_mutmut_orig'] = x__challenge_line__mutmut_orig # type: ignore # mutmut generated
mutants_x__challenge_line__mutmut['x__challenge_line__mutmut_1'] = x__challenge_line__mutmut_1 # type: ignore # mutmut generated
mutants_x__challenge_line__mutmut['x__challenge_line__mutmut_2'] = x__challenge_line__mutmut_2 # type: ignore # mutmut generated
mutants_x__challenge_line__mutmut['x__challenge_line__mutmut_3'] = x__challenge_line__mutmut_3 # type: ignore # mutmut generated
mutants_x__challenge_line__mutmut['x__challenge_line__mutmut_4'] = x__challenge_line__mutmut_4 # type: ignore # mutmut generated
mutants_x__challenge_line__mutmut['x__challenge_line__mutmut_5'] = x__challenge_line__mutmut_5 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cr_text__mutmut)
def _cr_text(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if float(cr).is_integer() else str(cr)


def x__cr_text__mutmut_orig(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if float(cr).is_integer() else str(cr)


def x__cr_text__mutmut_1(cr: float) -> str:
    if cr not in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if float(cr).is_integer() else str(cr)


def x__cr_text__mutmut_2(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if (float(cr).is_integer()) and False else str(cr)


def x__cr_text__mutmut_3(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if (float(cr).is_integer()) or True else str(cr)


def x__cr_text__mutmut_4(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(None) if float(cr).is_integer() else str(cr)


def x__cr_text__mutmut_5(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(None)) if float(cr).is_integer() else str(cr)


def x__cr_text__mutmut_6(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if float(None).is_integer() else str(cr)


def x__cr_text__mutmut_7(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if float(cr).is_integer() else str(None)

mutants_x__cr_text__mutmut['_mutmut_orig'] = x__cr_text__mutmut_orig # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_1'] = x__cr_text__mutmut_1 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_2'] = x__cr_text__mutmut_2 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_3'] = x__cr_text__mutmut_3 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_4'] = x__cr_text__mutmut_4 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_5'] = x__cr_text__mutmut_5 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_6'] = x__cr_text__mutmut_6 # type: ignore # mutmut generated
mutants_x__cr_text__mutmut['x__cr_text__mutmut_7'] = x__cr_text__mutmut_7 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__entry_line__mutmut)
def _entry_line(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_orig(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_1(entry: StatEntry) -> str:
    name = None
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_2(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name = f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_3(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name -= f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_4(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None or entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_5(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_6(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost >= 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_7(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 2:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_8(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name = f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"


def x__entry_line__mutmut_9(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name -= f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"

mutants_x__entry_line__mutmut['_mutmut_orig'] = x__entry_line__mutmut_orig # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_1'] = x__entry_line__mutmut_1 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_2'] = x__entry_line__mutmut_2 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_3'] = x__entry_line__mutmut_3 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_4'] = x__entry_line__mutmut_4 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_5'] = x__entry_line__mutmut_5 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_6'] = x__entry_line__mutmut_6 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_7'] = x__entry_line__mutmut_7 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_8'] = x__entry_line__mutmut_8 # type: ignore # mutmut generated
mutants_x__entry_line__mutmut['x__entry_line__mutmut_9'] = x__entry_line__mutmut_9 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_find_creature__mutmut)
def find_creature(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_orig(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_1(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = None
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_2(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(None)
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_3(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(None))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_4(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_5(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = None
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_6(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None and c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_7(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is not None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_8(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition != edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_9(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = None
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_10(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(None) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_11(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) != name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_12(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_13(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = None
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_14(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name not in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_15(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(None)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_16(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_17(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(None, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_18(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, None, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_19(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, None)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_20(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_21(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_22(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, )
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_23(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) >= 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_24(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 2:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_25(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = None
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_26(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted(None)[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_27(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            None
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_28(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(None)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_29(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {"XX, XX".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_30(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(None, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_31(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=None)


def x_find_creature__mutmut_32(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(key=lambda c: (c.edition != "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_33(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, )


def x_find_creature__mutmut_34(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: None)


def x_find_creature__mutmut_35(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition == "5.5e", c.third_party, c.id))


def x_find_creature__mutmut_36(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "XX5.5eXX", c.third_party, c.id))


def x_find_creature__mutmut_37(query: str, creatures: list[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise ToolError; no match raises ToolError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise ToolError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5E", c.third_party, c.id))

mutants_x_find_creature__mutmut['_mutmut_orig'] = x_find_creature__mutmut_orig # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_1'] = x_find_creature__mutmut_1 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_2'] = x_find_creature__mutmut_2 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_3'] = x_find_creature__mutmut_3 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_4'] = x_find_creature__mutmut_4 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_5'] = x_find_creature__mutmut_5 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_6'] = x_find_creature__mutmut_6 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_7'] = x_find_creature__mutmut_7 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_8'] = x_find_creature__mutmut_8 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_9'] = x_find_creature__mutmut_9 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_10'] = x_find_creature__mutmut_10 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_11'] = x_find_creature__mutmut_11 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_12'] = x_find_creature__mutmut_12 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_13'] = x_find_creature__mutmut_13 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_14'] = x_find_creature__mutmut_14 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_15'] = x_find_creature__mutmut_15 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_16'] = x_find_creature__mutmut_16 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_17'] = x_find_creature__mutmut_17 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_18'] = x_find_creature__mutmut_18 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_19'] = x_find_creature__mutmut_19 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_20'] = x_find_creature__mutmut_20 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_21'] = x_find_creature__mutmut_21 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_22'] = x_find_creature__mutmut_22 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_23'] = x_find_creature__mutmut_23 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_24'] = x_find_creature__mutmut_24 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_25'] = x_find_creature__mutmut_25 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_26'] = x_find_creature__mutmut_26 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_27'] = x_find_creature__mutmut_27 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_28'] = x_find_creature__mutmut_28 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_29'] = x_find_creature__mutmut_29 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_30'] = x_find_creature__mutmut_30 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_31'] = x_find_creature__mutmut_31 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_32'] = x_find_creature__mutmut_32 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_33'] = x_find_creature__mutmut_33 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_34'] = x_find_creature__mutmut_34 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_35'] = x_find_creature__mutmut_35 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_36'] = x_find_creature__mutmut_36 # type: ignore # mutmut generated
mutants_x_find_creature__mutmut['x_find_creature__mutmut_37'] = x_find_creature__mutmut_37 # type: ignore # mutmut generated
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
mutants_x__split_edition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__split_edition__mutmut)
def _split_edition(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition(" ")
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_orig(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition(" ")
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_1(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = None
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_2(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition(None)
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_3(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.partition(" ")
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_4(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition("XX XX")
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_5(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition(" ")
    if head or last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None


def x__split_edition__mutmut_6(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition(" ")
    if head and last not in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None

mutants_x__split_edition__mutmut['_mutmut_orig'] = x__split_edition__mutmut_orig # type: ignore # mutmut generated
mutants_x__split_edition__mutmut['x__split_edition__mutmut_1'] = x__split_edition__mutmut_1 # type: ignore # mutmut generated
mutants_x__split_edition__mutmut['x__split_edition__mutmut_2'] = x__split_edition__mutmut_2 # type: ignore # mutmut generated
mutants_x__split_edition__mutmut['x__split_edition__mutmut_3'] = x__split_edition__mutmut_3 # type: ignore # mutmut generated
mutants_x__split_edition__mutmut['x__split_edition__mutmut_4'] = x__split_edition__mutmut_4 # type: ignore # mutmut generated
mutants_x__split_edition__mutmut['x__split_edition__mutmut_5'] = x__split_edition__mutmut_5 # type: ignore # mutmut generated
mutants_x__split_edition__mutmut['x__split_edition__mutmut_6'] = x__split_edition__mutmut_6 # type: ignore # mutmut generated
mutants_x__suggest__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__suggest__mutmut)
def _suggest(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_orig(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_1(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = None
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_2(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(None)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_3(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(None, set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_4(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), None).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_5(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_6(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), ).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_7(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(None), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_8(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = None
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_9(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        None, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_10(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, None, n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_11(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=None, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_12(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=None
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_13(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_14(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_15(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_16(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_17(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(None), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_18(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_19(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = None
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_20(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(None) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')


def x__suggest__mutmut_21(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(None)


def x__suggest__mutmut_22(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {", ".join(None)}?')


def x__suggest__mutmut_23(query: str, name: str, pool: list[Creature]) -> None:
    """Raise ToolError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise ToolError(f'No SRD monster named "{query}". Did you mean: {"XX, XX".join(labels)}?')

mutants_x__suggest__mutmut['_mutmut_orig'] = x__suggest__mutmut_orig # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_1'] = x__suggest__mutmut_1 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_2'] = x__suggest__mutmut_2 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_3'] = x__suggest__mutmut_3 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_4'] = x__suggest__mutmut_4 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_5'] = x__suggest__mutmut_5 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_6'] = x__suggest__mutmut_6 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_7'] = x__suggest__mutmut_7 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_8'] = x__suggest__mutmut_8 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_9'] = x__suggest__mutmut_9 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_10'] = x__suggest__mutmut_10 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_11'] = x__suggest__mutmut_11 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_12'] = x__suggest__mutmut_12 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_13'] = x__suggest__mutmut_13 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_14'] = x__suggest__mutmut_14 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_15'] = x__suggest__mutmut_15 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_16'] = x__suggest__mutmut_16 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_17'] = x__suggest__mutmut_17 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_18'] = x__suggest__mutmut_18 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_19'] = x__suggest__mutmut_19 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_20'] = x__suggest__mutmut_20 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_21'] = x__suggest__mutmut_21 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_22'] = x__suggest__mutmut_22 # type: ignore # mutmut generated
mutants_x__suggest__mutmut['x__suggest__mutmut_23'] = x__suggest__mutmut_23 # type: ignore # mutmut generated
