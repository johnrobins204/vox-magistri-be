from __future__ import annotations

import copy
from collections.abc import Callable
from typing import Any

from app.models.base import DomainInvariantError
from app.models.character.character import Character
from app.models.character.progression import CharacterProgression
from app.models.conditions import normalize_conditions
from app.schemas.mutations import (
    AddConditionCommand,
    DamageCommand,
    HealCommand,
    LevelUpCommand,
    RemoveConditionCommand,
    TempHpCommand,
)


def _copy_character(character: Character) -> Character:
    copied = copy.deepcopy(character)
    return Character.model_validate(copied.model_dump(mode="json"))


def apply_damage(character: Character, command: DamageCommand) -> Character:
    result = _copy_character(character)
    result.take_damage(command.amount)
    return Character.model_validate(result.model_dump(mode="json"))


def apply_heal(character: Character, command: HealCommand) -> Character:
    result = _copy_character(character)
    result.heal(command.amount)
    return Character.model_validate(result.model_dump(mode="json"))


def apply_temp_hp(character: Character, command: TempHpCommand) -> Character:
    result = _copy_character(character)
    result.grant_temp_hp(command.amount)
    return Character.model_validate(result.model_dump(mode="json"))


def apply_add_condition(character: Character, command: AddConditionCommand) -> Character:
    result = _copy_character(character)
    conditions = normalize_conditions([*result.conditions, command.condition])
    if len(conditions) > 8:
        raise DomainInvariantError("A character cannot have more than eight conditions")
    result.conditions = conditions
    result.touch()
    return Character.model_validate(result.model_dump(mode="json"))


def apply_remove_condition(character: Character, command: RemoveConditionCommand) -> Character:
    result = _copy_character(character)
    target = command.condition.casefold()
    kept = [condition for condition in result.conditions if condition.casefold() != target]
    result.conditions = normalize_conditions(kept)
    result.touch()
    return Character.model_validate(result.model_dump(mode="json"))


def _progression_total(progression: CharacterProgression) -> int:
    total = sum(class_level.level for class_level in progression.classes)
    if total > 20:
        raise DomainInvariantError("Character progression cannot exceed level 20")
    return total if progression.classes else 1


def apply_level_up(
    character: Character,
    progression: CharacterProgression,
    command: LevelUpCommand,
) -> tuple[Character, CharacterProgression]:
    character_copy = _copy_character(character)
    progression_copy = CharacterProgression.model_validate(
        copy.deepcopy(progression).model_dump(mode="json")
    )

    before_total = _progression_total(progression_copy)
    if progression_copy.classes and character_copy.level != before_total:
        raise DomainInvariantError("Character level and CharacterProgression are inconsistent")

    if not progression_copy.classes and character_copy.level != 1:
        raise DomainInvariantError("Character level and CharacterProgression are inconsistent")

    progression_copy.add_or_advance_class(
        command.class_slug,
        subclass_slug=command.subclass_slug or "",
    )
    after_total = _progression_total(progression_copy)
    if after_total > 20:
        raise DomainInvariantError("Character progression cannot exceed level 20")

    character_copy.reconcile_progression(command.class_slug, after_total)
    result_character = Character.model_validate(character_copy.model_dump(mode="json"))
    result_progression = CharacterProgression.model_validate(
        progression_copy.model_dump(mode="json")
    )
    return result_character, result_progression


MUTATOR_REGISTRY: dict[
    str,
    Callable[[Character, Any], Character]
    | Callable[[Character, CharacterProgression, Any], tuple[Character, CharacterProgression]],
] = {
    "damage": apply_damage,
    "heal": apply_heal,
    "temp_hp": apply_temp_hp,
    "condition_add": apply_add_condition,
    "condition_remove": apply_remove_condition,
    "level_up": apply_level_up,
}


# Lowercase aliases make the registry convenient to read at call sites.
damage_mutator = apply_damage
heal_mutator = apply_heal
temp_hp_mutator = apply_temp_hp
add_condition_mutator = apply_add_condition
remove_condition_mutator = apply_remove_condition
level_up_mutator = apply_level_up

__all__ = [
    "MUTATOR_REGISTRY",
    "apply_add_condition",
    "apply_damage",
    "apply_heal",
    "apply_level_up",
    "apply_remove_condition",
    "apply_temp_hp",
]
