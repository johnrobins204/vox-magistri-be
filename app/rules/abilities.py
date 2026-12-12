def ability_modifier(score: int) -> int:
    """Return the standard D&D 5e modifier for an ability score."""
    return (score - 10) // 2
