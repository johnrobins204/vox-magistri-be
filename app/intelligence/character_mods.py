# intelligence/character_mods.py
"""
Pure ability-modifier helpers for character-aware dice (REQ-0022, SPEC-0017).

Not under tools/ so tool discovery ignores it. The first three functions are
pure; require_character only reads the tool context and never writes.
"""

__all__ = [
    "ABILITIES",
    "NO_CHARACTER",
    "ability_modifier",
    "ability_modifiers",
    "require_character",
    "weapon_ability",
    "server_ability_modifier",
    "server_proficiency_bonus",
    "server_skill_bonus",
    "server_save_bonus",
]

from app.intelligence.tools import ToolError

ABILITIES = ("STR", "DEX", "CON", "INT", "WIS", "CHA")
NO_CHARACTER = "No character on this session. Create or select a character first."


def ability_modifier(score: int) -> int:
    return (score - 10) // 2


def ability_modifiers(character: dict) -> dict[str, int]:
    abilities = character.get("abilities")
    if not isinstance(abilities, dict):
        return {}
    return {
        key: ability_modifier(value)
        for key, value in abilities.items()
        if isinstance(value, int) and not isinstance(value, bool)
    }


def weapon_ability(properties: list[str], mods: dict[str, int]) -> tuple[str, int]:
    names = {str(p).lower() for p in properties}
    str_mod = mods.get("STR", 0)
    dex_mod = mods.get("DEX", 0)
    if "finesse" in names:
        return ("DEX", dex_mod) if dex_mod > str_mod else ("STR", str_mod)
    if "ammunition" in names:
        return ("DEX", dex_mod)
    return ("STR", str_mod)


def _get(value, name, default=None):
    if isinstance(value, dict):
        return value.get(name, default)
    return getattr(value, name, default)


def server_ability_modifier(source, ability: str) -> int:
    """Read an ability modifier from a character or NPC profile without mutation."""
    name = ability.lower()
    short = name[:3].upper()
    abilities = _get(source, "abilities", {})
    if isinstance(abilities, dict):
        score = abilities.get(short, abilities.get(name, 10))
    else:
        score = _get(abilities, short, _get(abilities, name, 10))
    if not isinstance(score, int) or isinstance(score, bool):
        score = 10
    return (score - 10) // 2


def server_proficiency_bonus(source) -> int:
    level = _get(source, "level", 1)
    if not isinstance(level, int):
        progression = _get(source, "progression", {})
        level = _get(progression, "total_level", _get(progression, "level", 1))
    if not isinstance(level, int):
        level = 1
    return 2 + (max(1, level) - 1) // 4


def server_skill_bonus(source, skill: str) -> int:
    normalized = skill.strip().lower().replace("-", "_").replace(" ", "_")
    ability_map = {
        "athletics": "strength",
        "acrobatics": "dexterity",
        "sleight_of_hand": "dexterity",
        "stealth": "dexterity",
        "arcana": "intelligence",
        "history": "intelligence",
        "investigation": "intelligence",
        "nature": "intelligence",
        "religion": "intelligence",
        "animal_handling": "wisdom",
        "insight": "wisdom",
        "medicine": "wisdom",
        "perception": "wisdom",
        "survival": "wisdom",
        "deception": "charisma",
        "intimidation": "charisma",
        "performance": "charisma",
        "persuasion": "charisma",
    }
    ability = ability_map.get(normalized, "strength")
    bonus = server_ability_modifier(source, ability)

    economy = _get(source, "economy_profile", None)
    proficiencies = _get(economy, "proficiencies", {}) if economy is not None else {}
    if economy is None:
        proficiencies = _get(source, "proficiencies", {})
    if not isinstance(proficiencies, dict):
        proficiencies = {}
    skills = proficiencies.get("skills", proficiencies)
    state = skills.get(normalized) if isinstance(skills, dict) else None
    expertise = False
    proficient = False
    if state is True:
        proficient = True
    elif isinstance(state, dict):
        proficient = bool(state.get("proficient", False))
        expertise = bool(state.get("expertise", False))
    elif isinstance(state, str):
        proficient = state in ("proficient", "expertise")
        expertise = state == "expertise"

    if not proficient:
        direct = _get(_get(source, "skills", {}), normalized, None)
        if isinstance(direct, dict):
            proficient = bool(direct.get("proficient", False))
            expertise = bool(direct.get("expertise", False))
        elif hasattr(direct, "expertise") or hasattr(direct, "proficient"):
            proficient = bool(_get(direct, "proficient", False))
            expertise = bool(_get(direct, "expertise", False))

    pb = server_proficiency_bonus(source)
    if expertise:
        bonus += 2 * pb
    elif proficient:
        bonus += pb
    checks = (
        _get(economy, "checks_and_saves", {})
        if economy is not None
        else _get(source, "checks_and_saves", {})
    )
    if isinstance(checks, dict):
        misc = checks.get(normalized, {})
        if isinstance(misc, dict):
            bonus += int(misc.get("misc_bonus", 0))
    elif isinstance(checks, dict):
        bonus += int(checks.get(normalized, 0)) if isinstance(checks.get(normalized, 0), int) else 0
    return bonus


def server_save_bonus(source, ability: str) -> int:
    name = ability.lower()
    bonus = server_ability_modifier(source, name)
    economy = _get(source, "economy_profile", None)
    checks = _get(economy, "checks_and_saves", {}) if economy is not None else {}
    if economy is None:
        checks = _get(source, "checks_and_saves", {})
    state = checks.get(name) if isinstance(checks, dict) else None
    if isinstance(state, dict):
        proficient = bool(state.get("save_proficient", state.get("proficient", False)))
    else:
        proficient = bool(state)
    if not proficient:
        direct = _get(source, "checks_and_saves", {})
        state = direct.get(name) if isinstance(direct, dict) else None
        proficient = (
            bool(state.get("save_proficient", state.get("proficient", False)))
            if isinstance(state, dict)
            else bool(state)
        )
    if not proficient:
        proficiencies = _get(source, "proficiencies", {})
        saving = _get(proficiencies, "saving_throws", set())
        if isinstance(saving, set | list | tuple):
            short = name[:3].upper()
            proficient = name in {str(v).lower() for v in saving} or short in {
                str(v).upper() for v in saving
            }
    if proficient:
        bonus += server_proficiency_bonus(source)
    if isinstance(checks, dict):
        misc = checks.get(name, {})
        if isinstance(misc, dict):
            bonus += int(misc.get("misc_bonus", 0))
    return bonus


def require_character(context: dict) -> dict:
    store = context.get("store")
    session_id = context.get("session_id")
    if store is None or session_id is None:
        raise ToolError(NO_CHARACTER)
    try:
        character = store.get_character(session_id)
    except KeyError:
        raise ToolError(NO_CHARACTER) from None
    if character is None:
        raise ToolError(NO_CHARACTER)
    return character
