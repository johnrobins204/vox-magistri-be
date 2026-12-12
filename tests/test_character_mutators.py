import pytest

from app.models.base import DomainInvariantError
from app.models.character.character import Character
from app.models.character.progression import CharacterProgression
from app.schemas.mutations import (
    AddConditionCommand,
    DamageCommand,
    HealCommand,
    LevelUpCommand,
    RemoveConditionCommand,
    TempHpCommand,
)
from app.services.character_mutations import (
    apply_add_condition,
    apply_damage,
    apply_heal,
    apply_level_up,
    apply_remove_condition,
    apply_temp_hp,
)


def character(**values):
    base = {
        "identity": {"name": "Aria"},
        "hit_points": {"current": 10, "maximum": 20, "temporary": 5},
        "conditions": ["Blessed"],
    }
    base.update(values)
    return Character.model_validate(base)


def test_damage_absorbs_temp_hp_then_clamps_hp_without_mutating_source():
    source = character()
    before = source.model_copy(deep=True)
    result = apply_damage(source, DamageCommand(amount=8))
    assert result.hit_points.temporary == 0
    assert result.hit_points.current == 7
    assert source == before


def test_heal_clamps_and_negative_amount_fails_without_mutating_source():
    source = character(hit_points={"current": 18, "maximum": 20, "temporary": 5})
    before = source.model_copy(deep=True)
    assert apply_heal(source, HealCommand(amount=10)).hit_points.current == 20
    assert source == before
    with pytest.raises(DomainInvariantError):
        apply_heal(source, HealCommand.model_construct(amount=-1))
    assert source == before


def test_temp_hp_copies_and_replaces_only_for_higher_amount():
    source = character(hit_points={"current": 10, "maximum": 20, "temporary": 5})
    before = source.model_copy(deep=True)
    assert apply_temp_hp(source, TempHpCommand(amount=3)).hit_points.temporary == 5
    assert apply_temp_hp(source, TempHpCommand(amount=9)).hit_points.temporary == 9
    assert source == before


def test_conditions_normalize_deduplicate_and_enforce_eight_limit():
    source = character(conditions=["Blessed", "blessed", "Prone"])
    result = apply_add_condition(source, AddConditionCommand(condition="  blessed  "))
    assert result.conditions == ["Blessed", "Prone"]

    source = character(
        conditions=[
            "A",
            "B",
            "C",
            "D",
            "E",
            "F",
            "G",
            "H",
        ]
    )
    before = source.model_copy(deep=True)
    with pytest.raises(DomainInvariantError):
        apply_add_condition(source, AddConditionCommand(condition="I"))
    assert source == before

    removed = apply_remove_condition(source, RemoveConditionCommand(condition="c"))
    assert removed.conditions == ["A", "B", "D", "E", "F", "G", "H"]


def test_level_up_advances_one_class_and_reconciles_compact_fields():
    source = character(progression={"classes": [{"class_slug": "fighter", "level": 4}]})
    progression = CharacterProgression.model_validate(
        {"classes": [{"class_slug": "fighter", "level": 3}, {"class_slug": "rogue", "level": 1}]}
    )
    before_character = source.model_copy(deep=True)
    before_progression = progression.model_copy(deep=True)

    character_result, progression_result = apply_level_up(
        source,
        progression,
        LevelUpCommand(class_slug="fighter"),
    )

    assert progression_result.total_level == 5
    assert character_result.progression.total_level == 5
    assert character_result.progression.primary_class_slug == "fighter"
    assert source == before_character
    assert progression == before_progression


def test_level_up_rejects_max_level_and_malformed_progression():
    source = character(progression={"classes": [{"class_slug": "fighter", "level": 20}]})
    max_progression = CharacterProgression.model_validate(
        {"classes": [{"class_slug": "fighter", "level": 20}]}
    )
    with pytest.raises(DomainInvariantError):
        apply_level_up(source, max_progression, LevelUpCommand(class_slug="fighter"))

    malformed = CharacterProgression.model_validate(
        {
            "classes": [
                {"class_slug": "fighter", "level": 12},
                {"class_slug": "wizard", "level": 12},
            ]
        }
    )
    with pytest.raises(DomainInvariantError):
        apply_level_up(source, malformed, LevelUpCommand(class_slug="fighter"))
