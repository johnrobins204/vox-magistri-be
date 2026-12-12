from __future__ import annotations

import math
from typing import TYPE_CHECKING

from app.rules.proficiencies import (
    ProficiencyTier,
    SkillName,
    proficiency_multiplier,
)

if TYPE_CHECKING:
    from app.models.character.ability import AbilityName

SKILL_TO_ABILITY: dict[SkillName, AbilityName] = {
    "acrobatics": "dexterity",
    "animal_handling": "wisdom",
    "arcana": "intelligence",
    "athletics": "strength",
    "deception": "charisma",
    "history": "intelligence",
    "insight": "wisdom",
    "intimidation": "charisma",
    "investigation": "intelligence",
    "medicine": "wisdom",
    "nature": "intelligence",
    "perception": "wisdom",
    "performance": "charisma",
    "persuasion": "charisma",
    "religion": "intelligence",
    "sleight_of_hand": "dexterity",
    "stealth": "dexterity",
    "survival": "wisdom",
}


def ability_for_skill(skill: SkillName) -> AbilityName:
    return SKILL_TO_ABILITY[skill]


def skill_bonus(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus
