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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


def ability_for_skill(skill: SkillName) -> AbilityName:
    return SKILL_TO_ABILITY[skill]
mutants_x_skill_bonus__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_skill_bonus__mutmut)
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


def x_skill_bonus__mutmut_orig(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_1(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 1,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_2(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 1,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_3(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = None
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_4(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(None)
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_5(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus / proficiency_multiplier(tier))
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_6(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(None))
    return ability_modifier + proficiency_part + miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_7(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier + proficiency_part + miscellaneous_bonus - global_bonus


def x_skill_bonus__mutmut_8(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier + proficiency_part - miscellaneous_bonus + global_bonus


def x_skill_bonus__mutmut_9(
    *,
    ability_modifier: int,
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int = 0,
    global_bonus: int = 0,
) -> int:
    proficiency_part = math.floor(proficiency_bonus * proficiency_multiplier(tier))
    return ability_modifier - proficiency_part + miscellaneous_bonus + global_bonus

mutants_x_skill_bonus__mutmut['_mutmut_orig'] = x_skill_bonus__mutmut_orig # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_1'] = x_skill_bonus__mutmut_1 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_2'] = x_skill_bonus__mutmut_2 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_3'] = x_skill_bonus__mutmut_3 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_4'] = x_skill_bonus__mutmut_4 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_5'] = x_skill_bonus__mutmut_5 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_6'] = x_skill_bonus__mutmut_6 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_7'] = x_skill_bonus__mutmut_7 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_8'] = x_skill_bonus__mutmut_8 # type: ignore # mutmut generated
mutants_x_skill_bonus__mutmut['x_skill_bonus__mutmut_9'] = x_skill_bonus__mutmut_9 # type: ignore # mutmut generated
