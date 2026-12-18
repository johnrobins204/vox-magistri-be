# intelligence/monster_blocks.py
"""
Pure stat-block renderer for the /monster lookup (SPEC-0018 WP-5; ADR-0012, PAT-ARCH-011).

render_stat_block() turns one Creature into plain text: no I/O, no logging, no store.
Lines are omitted when empty; text from the catalog is never truncated or reworded.
find_creature() matches a typed name against the catalog (SPEC-0018 WP-6; REQ-0031).
"""


from app.reference.creatures import Creature, StatEntry

_ABILITIES = ("strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma")
_SPEED_ORDER = ("walk", "burrow", "climb", "fly", "swim")
_CR_FRACTIONS = {0.125: "1/8", 0.25: "1/4", 0.5: "1/2"}
_EDITION_YEAR = {"5e": "2014", "5.5e": "2024"}
_SECTIONS = (
    ("traits", "Traits"),
    ("actions", "Actions"),
    ("bonus_actions", "Bonus Actions"),
    ("reactions", "Reactions"),
    ("legendary_actions", "Legendary Actions"),
)


def render_stat_block(creature: Creature) -> str:
    lines = _header_lines(creature)
    lines.append(_ability_line(creature))
    lines.extend(_bonus_lines(creature))
    senses = _senses_line(creature)
    if senses:
        lines.append(senses)
    lines.append(f"Languages {creature.languages or '—'}")
    lines.append(_challenge_line(creature))
    lines.extend(_section_lines(creature))
    return "\n".join(lines)


def _header_lines(creature: Creature) -> list[str]:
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
    return lines


def _bonus_lines(creature: Creature) -> list[str]:
    lines: list[str] = []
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
    return lines


def _senses_line(creature: Creature) -> str:
    senses = [f"{key} {value} ft." for key, value in _in_order(creature.senses, ()) if value > 0]
    if creature.passive_perception is not None:
        senses.append(f"passive Perception {creature.passive_perception}")
    return "Senses " + ", ".join(senses) if senses else ""


def _section_lines(creature: Creature) -> list[str]:
    lines: list[str] = []
    for field, heading in _SECTIONS:
        entries = getattr(creature, field)
        if entries:
            lines.append("")
            lines.append(heading)
            lines.extend(_entry_line(entry) for entry in entries)
    return lines

def _title(creature: Creature) -> str:
    year = _EDITION_YEAR.get(creature.edition or "")
    return f"{creature.name} ({year})" if year else creature.name


def _with_detail(text: str, detail: str) -> str:
    return f"{text} ({detail})" if detail else text


def _in_order(mapping: dict, order: tuple) -> list:
    """Items by position in `order`; unknown keys follow, sorted by key."""
    rank = {key: index for index, key in enumerate(order)}
    return sorted(mapping.items(), key=lambda item: (rank.get(item[0], len(rank)), item[0]))


def _skill_name(key: str) -> str:
    return " ".join("of" if word == "of" else word.capitalize() for word in key.split("_"))


def _ability_line(creature: Creature) -> str:
    scores = creature.ability_scores
    parts = []
    for ability in _ABILITIES:
        score = getattr(scores, ability)
        modifier = (score - 10) // 2
        parts.append(f"{ability[:3].upper()} {score} ({modifier:+d})")
    return " ".join(parts)


def _challenge_line(creature: Creature) -> str:
    text = f"CR {_cr_text(creature.cr)}"
    if creature.experience_points is not None:
        text += f" (XP {creature.experience_points:,})"
    return text


def _cr_text(cr: float) -> str:
    if cr in _CR_FRACTIONS:
        return _CR_FRACTIONS[cr]
    return str(int(cr)) if float(cr).is_integer() else str(cr)


def _entry_line(entry: StatEntry) -> str:
    name = entry.name
    if entry.usage:
        name += f" ({entry.usage})"
    if entry.cost is not None and entry.cost > 1:
        name += f" (Costs {entry.cost} Actions)"
    return f"{name}. {entry.desc}"
