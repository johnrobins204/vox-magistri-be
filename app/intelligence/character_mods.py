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
from app.models.character.character import Character

ABILITIES = ("STR", "DEX", "CON", "INT", "WIS", "CHA")
_ABILITY_FIELDS = {
    "STR": "strength",
    "DEX": "dexterity",
    "CON": "constitution",
    "INT": "intelligence",
    "WIS": "wisdom",
    "CHA": "charisma",
}
NO_CHARACTER = "No character on this session. Create or select a character first."


def ability_modifier(score: int) -> int:
    return (score - 10) // 2


def ability_modifiers(character: Character) -> dict[str, int]:
    return {
        label: character.abilities.modifier(field)  # type: ignore[arg-type]
        for label, field in _ABILITY_FIELDS.items()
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


def server_ability_modifier(source, ability: str) -> int:
    """Read an ability modifier from a typed actor without mutation."""
    name = ability.lower()
    return source.abilities.modifier(name)  # type: ignore[arg-type]


def server_proficiency_bonus(source) -> int:
    return source.progression.proficiency_bonus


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

    tier = source.proficiencies.skill_tier(normalized)
    pb = server_proficiency_bonus(source)
    if tier == "expertise":
        bonus += 2 * pb
    elif tier == "proficient":
        bonus += pb
    elif tier == "half":
        bonus += pb // 2
    bonus += source.skills.miscellaneous_bonus(normalized)  # type: ignore[arg-type]
    return bonus


def server_save_bonus(source, ability: str) -> int:
    name = ability.lower()
    bonus = server_ability_modifier(source, name)
    if source.proficiencies.is_save_proficient(name):  # type: ignore[arg-type]
        bonus += server_proficiency_bonus(source)
    bonus += source.skills.miscellaneous_save_bonus(name)  # type: ignore[arg-type]
    return bonus


def require_character(context: dict) -> Character:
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
    return Character.model_validate(character)
