from typing import Literal

from pydantic import Field

from app.models.base import MutableDomainModel
from app.rules.abilities import ability_modifier

AbilityName = Literal[
    "strength",
    "dexterity",
    "constitution",
    "intelligence",
    "wisdom",
    "charisma",
]

ABILITY_NAMES: tuple[AbilityName, ...] = (
    "strength",
    "dexterity",
    "constitution",
    "intelligence",
    "wisdom",
    "charisma",
)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁAbilityScoresǁscore__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁmodifier__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁall_modifiers__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class AbilityScores(MutableDomainModel):
    """The six mutable ability scores for a character."""

    strength: int = Field(default=10, ge=0, le=30)
    dexterity: int = Field(default=10, ge=0, le=30)
    constitution: int = Field(default=10, ge=0, le=30)
    intelligence: int = Field(default=10, ge=0, le=30)
    wisdom: int = Field(default=10, ge=0, le=30)
    charisma: int = Field(default=10, ge=0, le=30)

    @_mutmut_mutated(mutants_xǁAbilityScoresǁscore__mutmut)
    def score(self, ability: AbilityName) -> int:
        return getattr(self, ability)

    def xǁAbilityScoresǁscore__mutmut_orig(self, ability: AbilityName) -> int:
        return getattr(self, ability)

    def xǁAbilityScoresǁscore__mutmut_1(self, ability: AbilityName) -> int:
        return getattr(None, ability)

    def xǁAbilityScoresǁscore__mutmut_2(self, ability: AbilityName) -> int:
        return getattr(self, None)

    def xǁAbilityScoresǁscore__mutmut_3(self, ability: AbilityName) -> int:
        return getattr(ability)

    def xǁAbilityScoresǁscore__mutmut_4(self, ability: AbilityName) -> int:
        return getattr(self, )

    @_mutmut_mutated(mutants_xǁAbilityScoresǁmodifier__mutmut)
    def modifier(self, ability: AbilityName) -> int:
        return ability_modifier(self.score(ability))

    def xǁAbilityScoresǁmodifier__mutmut_orig(self, ability: AbilityName) -> int:
        return ability_modifier(self.score(ability))

    def xǁAbilityScoresǁmodifier__mutmut_1(self, ability: AbilityName) -> int:
        return ability_modifier(None)

    def xǁAbilityScoresǁmodifier__mutmut_2(self, ability: AbilityName) -> int:
        return ability_modifier(self.score(None))

    @_mutmut_mutated(mutants_xǁAbilityScoresǁall_modifiers__mutmut)
    def all_modifiers(self) -> dict[AbilityName, int]:
        return {ability: self.modifier(ability) for ability in ABILITY_NAMES}

    def xǁAbilityScoresǁall_modifiers__mutmut_orig(self) -> dict[AbilityName, int]:
        return {ability: self.modifier(ability) for ability in ABILITY_NAMES}

    def xǁAbilityScoresǁall_modifiers__mutmut_1(self) -> dict[AbilityName, int]:
        return {ability: self.modifier(None) for ability in ABILITY_NAMES}

mutants_xǁAbilityScoresǁscore__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁscore__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁscore__mutmut['xǁAbilityScoresǁscore__mutmut_1'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁscore__mutmut_1') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁscore__mutmut['xǁAbilityScoresǁscore__mutmut_2'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁscore__mutmut_2') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁscore__mutmut['xǁAbilityScoresǁscore__mutmut_3'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁscore__mutmut_3') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁscore__mutmut['xǁAbilityScoresǁscore__mutmut_4'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁscore__mutmut_4') # type: ignore # mutmut generated

mutants_xǁAbilityScoresǁmodifier__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁmodifier__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁmodifier__mutmut['xǁAbilityScoresǁmodifier__mutmut_1'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁmodifier__mutmut_1') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁmodifier__mutmut['xǁAbilityScoresǁmodifier__mutmut_2'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁmodifier__mutmut_2') # type: ignore # mutmut generated

mutants_xǁAbilityScoresǁall_modifiers__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁall_modifiers__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁAbilityScoresǁall_modifiers__mutmut['xǁAbilityScoresǁall_modifiers__mutmut_1'] = _mutmut_get_class_attribute(AbilityScores, 'xǁAbilityScoresǁall_modifiers__mutmut_1') # type: ignore # mutmut generated
