import pytest

from app.models.character.skills import CharacterSkills
from app.rules.proficiencies import ProficiencyTier
from app.rules.skills import ability_for_skill, skill_bonus


def test_skill_ability_mapping() -> None:
    assert ability_for_skill("stealth") == "dexterity"
    assert ability_for_skill("arcana") == "intelligence"


@pytest.mark.parametrize(
    ("tier", "expected"),
    [
        (ProficiencyTier.NONE, 3),
        (ProficiencyTier.HALF, 4),
        (ProficiencyTier.PROFICIENT, 6),
        (ProficiencyTier.EXPERTISE, 9),
    ],
)
def test_skill_bonus_uses_proficiency_tier(tier: ProficiencyTier, expected: int) -> None:
    assert (
        skill_bonus(
            ability_modifier=2,
            proficiency_bonus=3,
            tier=tier,
            miscellaneous_bonus=1,
        )
        == expected
    )


def test_character_skills_exposes_stored_adjustments() -> None:
    skills = CharacterSkills(
        misc_skill_bonuses={"stealth": 2},
        misc_save_bonuses={"dexterity": 1},
        passive_bonuses={"perception": 5},
    )

    assert skills.miscellaneous_bonus("stealth") == 2
    assert skills.miscellaneous_save_bonus("dexterity") == 1
    assert skills.passive_bonus("perception") == 5
