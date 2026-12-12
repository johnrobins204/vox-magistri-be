def spell_save_dc(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell save DC from its three component bonuses."""
    return 8 + ability_modifier + proficiency_bonus + additional_bonus


def spell_attack_bonus(
    ability_modifier: int,
    proficiency_bonus: int,
    additional_bonus: int = 0,
) -> int:
    """Calculate a spell attack bonus from its component bonuses."""
    return ability_modifier + proficiency_bonus + additional_bonus
