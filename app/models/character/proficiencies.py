from __future__ import annotations

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.character.ability import AbilityName
from app.rules.proficiencies import (
    ProficiencyTier,
    SkillName,
    normalize_skill_name,
    proficiency_multiplier,
)


class CharacterProficiencies(MutableDomainModel):
    saving_throws: set[AbilityName] = Field(default_factory=set)

    half_skills: set[SkillName] = Field(default_factory=set)
    skills: set[SkillName] = Field(default_factory=set)
    expertise: set[SkillName] = Field(default_factory=set)

    armor: set[str] = Field(default_factory=set)
    weapons: set[str] = Field(default_factory=set)
    tools: set[str] = Field(default_factory=set)
    languages: set[str] = Field(default_factory=lambda: {"Common"})

    def skill_tier(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(skill_slug)
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def skill_multiplier(self, skill_slug: str) -> float:
        return proficiency_multiplier(self.skill_tier(skill_slug))

    def set_skill_tier(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def is_save_proficient(self, ability: AbilityName) -> bool:
        return ability in self.saving_throws

    @staticmethod
    def _normalize_skill(skill: str) -> SkillName:
        try:
            return normalize_skill_name(skill)
        except ValueError as exc:
            raise DomainInvariantError(str(exc)) from exc
