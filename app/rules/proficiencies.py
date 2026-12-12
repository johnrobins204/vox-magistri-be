from enum import Enum
from typing import Literal, cast, get_args

SkillName = Literal[
    "acrobatics",
    "animal_handling",
    "arcana",
    "athletics",
    "deception",
    "history",
    "insight",
    "intimidation",
    "investigation",
    "medicine",
    "nature",
    "perception",
    "performance",
    "persuasion",
    "religion",
    "sleight_of_hand",
    "stealth",
    "survival",
]


class ProficiencyTier(str, Enum):
    NONE = "none"
    HALF = "half"
    PROFICIENT = "proficient"
    EXPERTISE = "expertise"


SKILL_NAMES: tuple[SkillName, ...] = get_args(SkillName)

TIER_MULTIPLIERS: dict[ProficiencyTier, float] = {
    ProficiencyTier.NONE: 0.0,
    ProficiencyTier.HALF: 0.5,
    ProficiencyTier.PROFICIENT: 1.0,
    ProficiencyTier.EXPERTISE: 2.0,
}


def proficiency_multiplier(tier: ProficiencyTier) -> float:
    """Return the proficiency-bonus multiplier for a proficiency tier."""
    return TIER_MULTIPLIERS[tier]


def normalize_skill_name(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)
