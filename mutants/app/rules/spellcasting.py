from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_spell_save_dc__mutmut: MutantDict = {}  # type: ignore # mutmut generated
@_mutmut_mutated(mutants_x_spell_save_dc__mutmut)
def spell_save_dc(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 + ability_modifier + proficiency_bonus + additional_bonus
def x_spell_save_dc__mutmut_orig(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 + ability_modifier + proficiency_bonus + additional_bonus
def x_spell_save_dc__mutmut_1(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 1,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 + ability_modifier + proficiency_bonus + additional_bonus
def x_spell_save_dc__mutmut_2(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 + ability_modifier + proficiency_bonus - additional_bonus
def x_spell_save_dc__mutmut_3(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 + ability_modifier - proficiency_bonus + additional_bonus
def x_spell_save_dc__mutmut_4(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 - ability_modifier + proficiency_bonus + additional_bonus
def x_spell_save_dc__mutmut_5(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 9 + ability_modifier + proficiency_bonus + additional_bonus

mutants_x_spell_save_dc__mutmut['_mutmut_orig'] = x_spell_save_dc__mutmut_orig # type: ignore # mutmut generated
mutants_x_spell_save_dc__mutmut['x_spell_save_dc__mutmut_1'] = x_spell_save_dc__mutmut_1 # type: ignore # mutmut generated
mutants_x_spell_save_dc__mutmut['x_spell_save_dc__mutmut_2'] = x_spell_save_dc__mutmut_2 # type: ignore # mutmut generated
mutants_x_spell_save_dc__mutmut['x_spell_save_dc__mutmut_3'] = x_spell_save_dc__mutmut_3 # type: ignore # mutmut generated
mutants_x_spell_save_dc__mutmut['x_spell_save_dc__mutmut_4'] = x_spell_save_dc__mutmut_4 # type: ignore # mutmut generated
mutants_x_spell_save_dc__mutmut['x_spell_save_dc__mutmut_5'] = x_spell_save_dc__mutmut_5 # type: ignore # mutmut generated
mutants_x_spell_attack_bonus__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_spell_attack_bonus__mutmut)
def spell_attack_bonus(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell attack bonus from its component bonuses."""
    return ability_modifier + proficiency_bonus + additional_bonus


def x_spell_attack_bonus__mutmut_orig(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell attack bonus from its component bonuses."""
    return ability_modifier + proficiency_bonus + additional_bonus


def x_spell_attack_bonus__mutmut_1(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 1,
) -> int:
    """Calculate a spell attack bonus from its component bonuses."""
    return ability_modifier + proficiency_bonus + additional_bonus


def x_spell_attack_bonus__mutmut_2(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell attack bonus from its component bonuses."""
    return ability_modifier + proficiency_bonus - additional_bonus


def x_spell_attack_bonus__mutmut_3(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell attack bonus from its component bonuses."""
    return ability_modifier - proficiency_bonus + additional_bonus

mutants_x_spell_attack_bonus__mutmut['_mutmut_orig'] = x_spell_attack_bonus__mutmut_orig # type: ignore # mutmut generated
mutants_x_spell_attack_bonus__mutmut['x_spell_attack_bonus__mutmut_1'] = x_spell_attack_bonus__mutmut_1 # type: ignore # mutmut generated
mutants_x_spell_attack_bonus__mutmut['x_spell_attack_bonus__mutmut_2'] = x_spell_attack_bonus__mutmut_2 # type: ignore # mutmut generated
mutants_x_spell_attack_bonus__mutmut['x_spell_attack_bonus__mutmut_3'] = x_spell_attack_bonus__mutmut_3 # type: ignore # mutmut generated
