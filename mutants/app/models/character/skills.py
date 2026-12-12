from __future__ import annotations

from pydantic import Field

from app.models.base import MutableDomainModel
from app.models.character.ability import AbilityName
from app.rules.proficiencies import SkillName
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁpassive_bonus__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class CharacterSkills(MutableDomainModel):
    """Character-specific adjustments to checks and passive scores."""

    misc_skill_bonuses: dict[SkillName, int] = Field(default_factory=dict)
    misc_save_bonuses: dict[AbilityName, int] = Field(default_factory=dict)
    passive_bonuses: dict[SkillName, int] = Field(default_factory=dict)

    @_mutmut_mutated(mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut)
    def miscellaneous_bonus(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(skill, 0)

    def xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_orig(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(skill, 0)

    def xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_1(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(None, 0)

    def xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_2(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(skill, None)

    def xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_3(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(0)

    def xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_4(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(skill, )

    def xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_5(self, skill: SkillName) -> int:
        return self.misc_skill_bonuses.get(skill, 1)

    @_mutmut_mutated(mutants_xǁCharacterSkillsǁpassive_bonus__mutmut)
    def passive_bonus(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(skill, 0)

    def xǁCharacterSkillsǁpassive_bonus__mutmut_orig(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(skill, 0)

    def xǁCharacterSkillsǁpassive_bonus__mutmut_1(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(None, 0)

    def xǁCharacterSkillsǁpassive_bonus__mutmut_2(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(skill, None)

    def xǁCharacterSkillsǁpassive_bonus__mutmut_3(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(0)

    def xǁCharacterSkillsǁpassive_bonus__mutmut_4(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(skill, )

    def xǁCharacterSkillsǁpassive_bonus__mutmut_5(self, skill: SkillName) -> int:
        return self.passive_bonuses.get(skill, 1)

    @_mutmut_mutated(mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut)
    def miscellaneous_save_bonus(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(ability, 0)

    def xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_orig(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(ability, 0)

    def xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_1(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(None, 0)

    def xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_2(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(ability, None)

    def xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_3(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(0)

    def xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_4(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(ability, )

    def xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_5(self, ability: AbilityName) -> int:
        return self.misc_save_bonuses.get(ability, 1)

mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_1'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_2'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_3'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_4'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_5'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_bonus__mutmut_5') # type: ignore # mutmut generated

mutants_xǁCharacterSkillsǁpassive_bonus__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁpassive_bonus__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁpassive_bonus__mutmut['xǁCharacterSkillsǁpassive_bonus__mutmut_1'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁpassive_bonus__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁpassive_bonus__mutmut['xǁCharacterSkillsǁpassive_bonus__mutmut_2'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁpassive_bonus__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁpassive_bonus__mutmut['xǁCharacterSkillsǁpassive_bonus__mutmut_3'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁpassive_bonus__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁpassive_bonus__mutmut['xǁCharacterSkillsǁpassive_bonus__mutmut_4'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁpassive_bonus__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁpassive_bonus__mutmut['xǁCharacterSkillsǁpassive_bonus__mutmut_5'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁpassive_bonus__mutmut_5') # type: ignore # mutmut generated

mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_1'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_2'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_3'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_4'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut['xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_5'] = _mutmut_get_class_attribute(CharacterSkills, 'xǁCharacterSkillsǁmiscellaneous_save_bonus__mutmut_5') # type: ignore # mutmut generated
