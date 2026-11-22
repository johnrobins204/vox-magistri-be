from __future__ import annotations

import math

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.character.identity import AbilityName, AbilityScores
from app.models.character.proficiencies import CharacterProficiencies

SKILL_TO_ABILITY: dict[str, AbilityName] = {
    "acrobatics": "dex",
    "animal_handling": "wis",
    "arcana": "int",
    "athletics": "str",
    "deception": "cha",
    "history": "int",
    "insight": "wis",
    "intimidation": "cha",
    "investigation": "int",
    "medicine": "wis",
    "nature": "int",
    "perception": "wis",
    "performance": "cha",
    "persuasion": "cha",
    "religion": "int",
    "sleight_of_hand": "dex",
    "stealth": "dex",
    "survival": "wis",
}


def normalize_skill_name(skill: str) -> str:
    return skill.strip().lower().replace("-", "_").replace(" ", "_")


class CharacterSkills(MutableDomainModel):
    """Per-skill misc bonuses and modifier calculation helpers."""

    misc_skill_bonuses: dict[str, int] = Field(default_factory=dict)
    misc_save_bonuses: dict[AbilityName, int] = Field(default_factory=dict)
    passive_bonuses: dict[str, int] = Field(default_factory=dict)

    def skill_bonus(
        self,
        skill: str,
        *,
        abilities: AbilityScores,
        proficiencies: CharacterProficiencies,
        proficiency_bonus: int,
        global_check_bonus: int = 0,
    ) -> int:
        key = normalize_skill_name(skill)
        if key not in SKILL_TO_ABILITY:
            raise DomainInvariantError(f"Unknown 5e skill: {skill}")
        ability = SKILL_TO_ABILITY[key]
        base = abilities.modifier(ability)
        mult = proficiencies.skill_multiplier(key)
        prof_part = math.floor(proficiency_bonus * mult)
        misc = self.misc_skill_bonuses.get(key, 0)
        return base + prof_part + misc + global_check_bonus

    def passive_score(
        self,
        skill: str,
        *,
        abilities: AbilityScores,
        proficiencies: CharacterProficiencies,
        proficiency_bonus: int,
        advantage_offset: int = 0,
    ) -> int:
        key = normalize_skill_name(skill)
        total = self.skill_bonus(
            key,
            abilities=abilities,
            proficiencies=proficiencies,
            proficiency_bonus=proficiency_bonus,
        )
        return 10 + total + self.passive_bonuses.get(key, 0) + advantage_offset

    def save_bonus(
        self,
        ability: AbilityName,
        *,
        abilities: AbilityScores,
        proficiencies: CharacterProficiencies,
        proficiency_bonus: int,
        global_save_bonus: int = 0,
    ) -> int:
        base = abilities.modifier(ability)
        prof_part = proficiency_bonus if proficiencies.is_save_proficient(ability) else 0
        misc = self.misc_save_bonuses.get(ability, 0)
        return base + prof_part + misc + global_save_bonus
