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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁCharacterProficienciesǁskill_tier__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_multiplier__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁis_save_proficient__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁ_normalize_skill__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class CharacterProficiencies(MutableDomainModel):
    saving_throws: set[AbilityName] = Field(default_factory=set)

    half_skills: set[SkillName] = Field(default_factory=set)
    skills: set[SkillName] = Field(default_factory=set)
    expertise: set[SkillName] = Field(default_factory=set)

    armor: set[str] = Field(default_factory=set)
    weapons: set[str] = Field(default_factory=set)
    tools: set[str] = Field(default_factory=set)
    languages: set[str] = Field(default_factory=lambda: {"Common"})

    @_mutmut_mutated(mutants_xǁCharacterProficienciesǁskill_tier__mutmut)
    def skill_tier(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(skill_slug)
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def xǁCharacterProficienciesǁskill_tier__mutmut_orig(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(skill_slug)
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def xǁCharacterProficienciesǁskill_tier__mutmut_1(self, skill_slug: str) -> ProficiencyTier:
        key = None
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def xǁCharacterProficienciesǁskill_tier__mutmut_2(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(None)
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def xǁCharacterProficienciesǁskill_tier__mutmut_3(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(skill_slug)
        if key not in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def xǁCharacterProficienciesǁskill_tier__mutmut_4(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(skill_slug)
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key not in self.skills:
            return ProficiencyTier.PROFICIENT
        if key in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    def xǁCharacterProficienciesǁskill_tier__mutmut_5(self, skill_slug: str) -> ProficiencyTier:
        key = self._normalize_skill(skill_slug)
        if key in self.expertise:
            return ProficiencyTier.EXPERTISE
        if key in self.skills:
            return ProficiencyTier.PROFICIENT
        if key not in self.half_skills:
            return ProficiencyTier.HALF
        return ProficiencyTier.NONE

    @_mutmut_mutated(mutants_xǁCharacterProficienciesǁskill_multiplier__mutmut)
    def skill_multiplier(self, skill_slug: str) -> float:
        return proficiency_multiplier(self.skill_tier(skill_slug))

    def xǁCharacterProficienciesǁskill_multiplier__mutmut_orig(self, skill_slug: str) -> float:
        return proficiency_multiplier(self.skill_tier(skill_slug))

    def xǁCharacterProficienciesǁskill_multiplier__mutmut_1(self, skill_slug: str) -> float:
        return proficiency_multiplier(None)

    def xǁCharacterProficienciesǁskill_multiplier__mutmut_2(self, skill_slug: str) -> float:
        return proficiency_multiplier(self.skill_tier(None))

    @_mutmut_mutated(mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut)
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

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_orig(self, skill_slug: str, tier: ProficiencyTier) -> None:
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

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_1(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = None
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_2(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(None)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_3(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(None)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_4(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(None)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_5(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(None)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_6(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier != ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_7(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(None)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_8(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier != ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_9(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(None)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_10(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier != ProficiencyTier.EXPERTISE:
            self.expertise.add(key)

    def xǁCharacterProficienciesǁset_skill_tier__mutmut_11(self, skill_slug: str, tier: ProficiencyTier) -> None:
        key = self._normalize_skill(skill_slug)
        self.half_skills.discard(key)
        self.skills.discard(key)
        self.expertise.discard(key)
        if tier == ProficiencyTier.HALF:
            self.half_skills.add(key)
        elif tier == ProficiencyTier.PROFICIENT:
            self.skills.add(key)
        elif tier == ProficiencyTier.EXPERTISE:
            self.expertise.add(None)

    @_mutmut_mutated(mutants_xǁCharacterProficienciesǁis_save_proficient__mutmut)
    def is_save_proficient(self, ability: AbilityName) -> bool:
        return ability in self.saving_throws

    def xǁCharacterProficienciesǁis_save_proficient__mutmut_orig(self, ability: AbilityName) -> bool:
        return ability in self.saving_throws

    def xǁCharacterProficienciesǁis_save_proficient__mutmut_1(self, ability: AbilityName) -> bool:
        return ability not in self.saving_throws

    @staticmethod
    @_mutmut_mutated(mutants_xǁCharacterProficienciesǁ_normalize_skill__mutmut)
    def _normalize_skill(skill: str) -> SkillName:
        try:
            return normalize_skill_name(skill)
        except ValueError as exc:
            raise DomainInvariantError(str(exc)) from exc

    @staticmethod
    def xǁCharacterProficienciesǁ_normalize_skill__mutmut_orig(skill: str) -> SkillName:
        try:
            return normalize_skill_name(skill)
        except ValueError as exc:
            raise DomainInvariantError(str(exc)) from exc

    @staticmethod
    def xǁCharacterProficienciesǁ_normalize_skill__mutmut_1(skill: str) -> SkillName:
        try:
            return normalize_skill_name(None)
        except ValueError as exc:
            raise DomainInvariantError(str(exc)) from exc

    @staticmethod
    def xǁCharacterProficienciesǁ_normalize_skill__mutmut_2(skill: str) -> SkillName:
        try:
            return normalize_skill_name(skill)
        except ValueError as exc:
            raise DomainInvariantError(None) from exc

    @staticmethod
    def xǁCharacterProficienciesǁ_normalize_skill__mutmut_3(skill: str) -> SkillName:
        try:
            return normalize_skill_name(skill)
        except ValueError as exc:
            raise DomainInvariantError(str(None)) from exc

mutants_xǁCharacterProficienciesǁskill_tier__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_tier__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_tier__mutmut['xǁCharacterProficienciesǁskill_tier__mutmut_1'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_tier__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_tier__mutmut['xǁCharacterProficienciesǁskill_tier__mutmut_2'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_tier__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_tier__mutmut['xǁCharacterProficienciesǁskill_tier__mutmut_3'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_tier__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_tier__mutmut['xǁCharacterProficienciesǁskill_tier__mutmut_4'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_tier__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_tier__mutmut['xǁCharacterProficienciesǁskill_tier__mutmut_5'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_tier__mutmut_5') # type: ignore # mutmut generated

mutants_xǁCharacterProficienciesǁskill_multiplier__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_multiplier__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_multiplier__mutmut['xǁCharacterProficienciesǁskill_multiplier__mutmut_1'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_multiplier__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁskill_multiplier__mutmut['xǁCharacterProficienciesǁskill_multiplier__mutmut_2'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁskill_multiplier__mutmut_2') # type: ignore # mutmut generated

mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_1'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_2'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_3'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_4'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_5'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_6'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_7'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_8'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_9'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_10'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁset_skill_tier__mutmut['xǁCharacterProficienciesǁset_skill_tier__mutmut_11'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁset_skill_tier__mutmut_11') # type: ignore # mutmut generated

mutants_xǁCharacterProficienciesǁis_save_proficient__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁis_save_proficient__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁis_save_proficient__mutmut['xǁCharacterProficienciesǁis_save_proficient__mutmut_1'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁis_save_proficient__mutmut_1') # type: ignore # mutmut generated

mutants_xǁCharacterProficienciesǁ_normalize_skill__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁ_normalize_skill__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁ_normalize_skill__mutmut['xǁCharacterProficienciesǁ_normalize_skill__mutmut_1'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁ_normalize_skill__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁ_normalize_skill__mutmut['xǁCharacterProficienciesǁ_normalize_skill__mutmut_2'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁ_normalize_skill__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterProficienciesǁ_normalize_skill__mutmut['xǁCharacterProficienciesǁ_normalize_skill__mutmut_3'] = _mutmut_get_class_attribute(CharacterProficiencies, 'xǁCharacterProficienciesǁ_normalize_skill__mutmut_3') # type: ignore # mutmut generated
