import pytest

from app.models.base import DomainInvariantError
from app.models.character.proficiencies import CharacterProficiencies
from app.rules.proficiencies import ProficiencyTier, proficiency_multiplier


@pytest.mark.parametrize(
    ("tier", "expected"),
    [
        (ProficiencyTier.NONE, 0.0),
        (ProficiencyTier.HALF, 0.5),
        (ProficiencyTier.PROFICIENT, 1.0),
        (ProficiencyTier.EXPERTISE, 2.0),
    ],
)
def test_proficiency_multiplier(tier: ProficiencyTier, expected: float) -> None:
    assert proficiency_multiplier(tier) == expected


def test_character_proficiencies_set_and_replace_skill_tiers() -> None:
    proficiencies = CharacterProficiencies()

    proficiencies.set_skill_tier("sleight-of-hand", ProficiencyTier.HALF)
    assert proficiencies.skill_tier("sleight of hand") == ProficiencyTier.HALF

    proficiencies.set_skill_tier("sleight of hand", ProficiencyTier.EXPERTISE)
    assert proficiencies.skill_tier("sleight_of_hand") == ProficiencyTier.EXPERTISE
    assert proficiencies.skill_multiplier("sleight_of_hand") == 2.0

    proficiencies.set_skill_tier("sleight_of_hand", ProficiencyTier.NONE)
    assert proficiencies.skill_tier("sleight_of_hand") == ProficiencyTier.NONE


def test_character_proficiencies_reject_unknown_skills() -> None:
    proficiencies = CharacterProficiencies()

    with pytest.raises(DomainInvariantError, match="Unknown skill"):
        proficiencies.set_skill_tier("flying", ProficiencyTier.PROFICIENT)
