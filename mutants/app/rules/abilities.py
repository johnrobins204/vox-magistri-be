from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_ability_modifier__mutmut: MutantDict = {}  # type: ignore # mutmut generated
@_mutmut_mutated(mutants_x_ability_modifier__mutmut)
def ability_modifier(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score - 10) // 2
def x_ability_modifier__mutmut_orig(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score - 10) // 2
def x_ability_modifier__mutmut_1(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score - 10) / 2
def x_ability_modifier__mutmut_2(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score + 10) // 2
def x_ability_modifier__mutmut_3(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score - 11) // 2
def x_ability_modifier__mutmut_4(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score - 10) // 3

mutants_x_ability_modifier__mutmut['_mutmut_orig'] = x_ability_modifier__mutmut_orig # type: ignore # mutmut generated
mutants_x_ability_modifier__mutmut['x_ability_modifier__mutmut_1'] = x_ability_modifier__mutmut_1 # type: ignore # mutmut generated
mutants_x_ability_modifier__mutmut['x_ability_modifier__mutmut_2'] = x_ability_modifier__mutmut_2 # type: ignore # mutmut generated
mutants_x_ability_modifier__mutmut['x_ability_modifier__mutmut_3'] = x_ability_modifier__mutmut_3 # type: ignore # mutmut generated
mutants_x_ability_modifier__mutmut['x_ability_modifier__mutmut_4'] = x_ability_modifier__mutmut_4 # type: ignore # mutmut generated
