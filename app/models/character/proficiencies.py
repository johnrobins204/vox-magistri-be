from __future__ import annotations

from enum import Enum

from pydantic import Field

from app.models.base import MutableDomainModel
from app.models.character.identity import AbilityName


class ProficiencyTier(str, Enum):
    NONE = "none"
    HALF = "half"
    PROFICIENT = "proficient"
    EXPERTISE = "expertise"


TIER_MULTIPLIERS: dict[ProficiencyTier, float] = {
    ProficiencyTier.NONE: 0.0,
    ProficiencyTier.HALF: 0.5,
    ProficiencyTier.PROFICIENT: 1.0,
    ProficiencyTier.EXPERTISE: 2.0,
}


class CharacterProficiencies(MutableDomainModel):
    """Tracks saving throw, skill, weapon, armor, tool, and language proficiencies."""

    saving_throws: set[AbilityName] = Field(default_factory=set)
    skills: dict[str, ProficiencyTier] = Field(default_factory=dict)
    armor: list[str] = Field(default_factory=list)
    weapons: list[str] = Field(default_factory=list)
    tools: dict[str, ProficiencyTier] = Field(default_factory=dict)
    languages: list[str] = Field(default_factory=lambda: ["Common"])

    def skill_tier(self, skill_slug: str) -> ProficiencyTier:
        key = skill_slug.strip().lower().replace(" ", "_")
        return self.skills.get(key, ProficiencyTier.NONE)

    def skill_multiplier(self, skill_slug: str) -> float:
        return TIER_MULTIPLIERS[self.skill_tier(skill_slug)]

    def set_skill_tier(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = skill_slug.strip().lower().replace(" ", "_")
        if tier == ProficiencyTier.NONE:
            self.skills.pop(key, None)
        else:
            self.skills[key] = tier

    def is_save_proficient(self, ability: AbilityName) -> bool:
        return ability in self.saving_throws
