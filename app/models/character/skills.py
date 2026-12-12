from __future__ import annotations

from pydantic import Field

from app.models.base import MutableDomainModel
from app.models.character.ability import AbilityName
from app.rules.proficiencies import SkillName


class CharacterSkills(MutableDomainModel):
    """Character-specific adjustments to checks and passive scores."""

    misc_skill_bonuses: dict[SkillName, int] = Field(default_factory=dict)
    misc_save_bonuses: dict[AbilityName, int] = Field(default_factory=dict)
    passive_bonuses: dict[SkillName, int] = Field(default_factory=dict)

    def miscellaneous_bonus(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(skill, 0)

    def passive_bonus(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(skill, 0)

    def miscellaneous_save_bonus(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(ability, 0)
