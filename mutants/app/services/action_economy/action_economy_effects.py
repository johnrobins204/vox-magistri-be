"""Pure state transitions, step type guards, and effect helpers for action economy."""

from __future__ import annotations

from typing import Any, Literal, Protocol, TypeGuard, runtime_checkable

from app.models.action_economy import NPCProfile
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.schemas.action_economy import CastStep
from app.schemas.mutations import DamageCommand
from app.services.action_economy.action_economy_resolutions import (
    recharge_resources,
    resolve_participant_actor,
)
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.services.character_mutations import apply_damage
from app.services.encounter_transitions import advance_turn
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@runtime_checkable
class ActionIdStep(Protocol):
    kind: Literal["action", "bonus", "reaction"]
    action_id: str


@runtime_checkable
class SpellIdStep(Protocol):
    kind: Literal["cast"]
    spell_id: str


@runtime_checkable
class ResourceIdStep(Protocol):
    kind: Literal["resource"]
    resource_id: str


@runtime_checkable
class MoveDistanceStep(Protocol):
    kind: Literal["move"]
    distance_feet: int
mutants_x_has_action_id__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_has_action_id__mutmut)
def has_action_id(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_orig(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_1(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "bonus", "reaction") or isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_2(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(None, "kind", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_3(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, None, None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_4(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr("kind", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_5(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_6(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", ) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_7(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "XXkindXX", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_8(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "KIND", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_9(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) not in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_10(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("XXactionXX", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_11(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("ACTION", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_12(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "XXbonusXX", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_13(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "BONUS", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_14(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "bonus", "XXreactionXX") and isinstance(
        getattr(step, "action_id", None), str
    )


def x_has_action_id__mutmut_15(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "bonus", "REACTION") and isinstance(
        getattr(step, "action_id", None), str
    )

mutants_x_has_action_id__mutmut['_mutmut_orig'] = x_has_action_id__mutmut_orig # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_1'] = x_has_action_id__mutmut_1 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_2'] = x_has_action_id__mutmut_2 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_3'] = x_has_action_id__mutmut_3 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_4'] = x_has_action_id__mutmut_4 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_5'] = x_has_action_id__mutmut_5 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_6'] = x_has_action_id__mutmut_6 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_7'] = x_has_action_id__mutmut_7 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_8'] = x_has_action_id__mutmut_8 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_9'] = x_has_action_id__mutmut_9 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_10'] = x_has_action_id__mutmut_10 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_11'] = x_has_action_id__mutmut_11 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_12'] = x_has_action_id__mutmut_12 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_13'] = x_has_action_id__mutmut_13 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_14'] = x_has_action_id__mutmut_14 # type: ignore # mutmut generated
mutants_x_has_action_id__mutmut['x_has_action_id__mutmut_15'] = x_has_action_id__mutmut_15 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_is_cast_step__mutmut)
def is_cast_step(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_orig(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_1(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) and (
        getattr(step, "kind", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_2(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) == "cast" or isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_3(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(None, "kind", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_4(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, None, None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_5(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr("kind", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_6(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_7(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", ) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_8(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "XXkindXX", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_9(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "KIND", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_10(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) != "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_11(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) == "XXcastXX" and isinstance(getattr(step, "spell_id", None), str)
    )


def x_is_cast_step__mutmut_12(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) == "CAST" and isinstance(getattr(step, "spell_id", None), str)
    )

mutants_x_is_cast_step__mutmut['_mutmut_orig'] = x_is_cast_step__mutmut_orig # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_1'] = x_is_cast_step__mutmut_1 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_2'] = x_is_cast_step__mutmut_2 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_3'] = x_is_cast_step__mutmut_3 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_4'] = x_is_cast_step__mutmut_4 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_5'] = x_is_cast_step__mutmut_5 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_6'] = x_is_cast_step__mutmut_6 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_7'] = x_is_cast_step__mutmut_7 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_8'] = x_is_cast_step__mutmut_8 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_9'] = x_is_cast_step__mutmut_9 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_10'] = x_is_cast_step__mutmut_10 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_11'] = x_is_cast_step__mutmut_11 # type: ignore # mutmut generated
mutants_x_is_cast_step__mutmut['x_is_cast_step__mutmut_12'] = x_is_cast_step__mutmut_12 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_is_resource_step__mutmut)
def is_resource_step(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_orig(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_1(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) == "resource" or isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_2(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(None, "kind", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_3(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, None, None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_4(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr("kind", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_5(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_6(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", ) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_7(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "XXkindXX", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_8(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "KIND", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_9(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) != "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_10(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) == "XXresourceXX" and isinstance(
        getattr(step, "resource_id", None), str
    )


def x_is_resource_step__mutmut_11(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) == "RESOURCE" and isinstance(
        getattr(step, "resource_id", None), str
    )

mutants_x_is_resource_step__mutmut['_mutmut_orig'] = x_is_resource_step__mutmut_orig # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_1'] = x_is_resource_step__mutmut_1 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_2'] = x_is_resource_step__mutmut_2 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_3'] = x_is_resource_step__mutmut_3 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_4'] = x_is_resource_step__mutmut_4 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_5'] = x_is_resource_step__mutmut_5 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_6'] = x_is_resource_step__mutmut_6 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_7'] = x_is_resource_step__mutmut_7 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_8'] = x_is_resource_step__mutmut_8 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_9'] = x_is_resource_step__mutmut_9 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_10'] = x_is_resource_step__mutmut_10 # type: ignore # mutmut generated
mutants_x_is_resource_step__mutmut['x_is_resource_step__mutmut_11'] = x_is_resource_step__mutmut_11 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_is_move_step__mutmut)
def is_move_step(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_orig(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_1(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) == "move" or isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_2(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(None, "kind", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_3(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, None, None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_4(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr("kind", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_5(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_6(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", ) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_7(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "XXkindXX", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_8(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "KIND", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_9(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) != "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_10(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) == "XXmoveXX" and isinstance(
        getattr(step, "distance_feet", None), int
    )


def x_is_move_step__mutmut_11(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) == "MOVE" and isinstance(
        getattr(step, "distance_feet", None), int
    )

mutants_x_is_move_step__mutmut['_mutmut_orig'] = x_is_move_step__mutmut_orig # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_1'] = x_is_move_step__mutmut_1 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_2'] = x_is_move_step__mutmut_2 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_3'] = x_is_move_step__mutmut_3 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_4'] = x_is_move_step__mutmut_4 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_5'] = x_is_move_step__mutmut_5 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_6'] = x_is_move_step__mutmut_6 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_7'] = x_is_move_step__mutmut_7 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_8'] = x_is_move_step__mutmut_8 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_9'] = x_is_move_step__mutmut_9 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_10'] = x_is_move_step__mutmut_10 # type: ignore # mutmut generated
mutants_x_is_move_step__mutmut['x_is_move_step__mutmut_11'] = x_is_move_step__mutmut_11 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_resolve_actor_walk_speed__mutmut)
def resolve_actor_walk_speed(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_orig(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_1(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is not None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_2(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) != (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_3(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is not None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_4(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError(None)
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_5(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("XXactor resolution must select exactly one sourceXX")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_6(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("ACTOR RESOLUTION MUST SELECT EXACTLY ONE SOURCE")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_7(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_8(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("unreachable")


def x_resolve_actor_walk_speed__mutmut_9(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError(None)


def x_resolve_actor_walk_speed__mutmut_10(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("XXunreachableXX")


def x_resolve_actor_walk_speed__mutmut_11(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> int:
    if (character is None) == (npc_profile is None):
        raise ActionEconomyError("actor resolution must select exactly one source")
    if character is not None:
        return character.economy_profile.combat_stats.speed_walk
    if npc_profile is not None:
        return npc_profile.combat_stats.speed_walk
    raise AssertionError("UNREACHABLE")

mutants_x_resolve_actor_walk_speed__mutmut['_mutmut_orig'] = x_resolve_actor_walk_speed__mutmut_orig # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_1'] = x_resolve_actor_walk_speed__mutmut_1 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_2'] = x_resolve_actor_walk_speed__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_3'] = x_resolve_actor_walk_speed__mutmut_3 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_4'] = x_resolve_actor_walk_speed__mutmut_4 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_5'] = x_resolve_actor_walk_speed__mutmut_5 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_6'] = x_resolve_actor_walk_speed__mutmut_6 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_7'] = x_resolve_actor_walk_speed__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_8'] = x_resolve_actor_walk_speed__mutmut_8 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_9'] = x_resolve_actor_walk_speed__mutmut_9 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_10'] = x_resolve_actor_walk_speed__mutmut_10 # type: ignore # mutmut generated
mutants_x_resolve_actor_walk_speed__mutmut['x_resolve_actor_walk_speed__mutmut_11'] = x_resolve_actor_walk_speed__mutmut_11 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_finalize_end_of_turn__mutmut)
def finalize_end_of_turn(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_orig(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_1(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = None
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_2(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        None,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_3(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=None,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_4(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_5(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_6(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = None
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_7(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        None,
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_8(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_9(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_10(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id != next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_11(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = None
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_12(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None or next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_13(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None or next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_14(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_15(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_16(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = None
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_17(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(None, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_18(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, None, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_19(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, None)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_20(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_21(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_22(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, )
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_23(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = None
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_24(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(None, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_25(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, None)
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_26(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_27(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_28(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, )
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_29(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "XXturnXX")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_30(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "TURN")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_31(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["XXcharacterXX"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_32(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["CHARACTER"] is not None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_33(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is None:
            updated_character = Character.model_validate(recharged["character"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_34(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = None
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_35(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(None)
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_36(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["XXcharacterXX"])
    return next_encounter, updated_character


def x_finalize_end_of_turn__mutmut_37(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> tuple[EncounterState, Character | None]:
    next_encounter = advance_turn(
        encounter,
        character=character,
    )
    next_actor = next(
        (
            participant
            for participant in next_encounter.participants
            if participant.id == next_encounter.active_participant_id
        ),
        None,
    )
    updated_character = character
    if updated_character is not None and next_actor is not None and next_actor.character_link:
        resolved = resolve_participant_actor(next_encounter, next_actor.id, updated_character)
        recharged = recharge_resources(resolved.character, None, "turn")
        if recharged["character"] is not None:
            updated_character = Character.model_validate(recharged["CHARACTER"])
    return next_encounter, updated_character

mutants_x_finalize_end_of_turn__mutmut['_mutmut_orig'] = x_finalize_end_of_turn__mutmut_orig # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_1'] = x_finalize_end_of_turn__mutmut_1 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_2'] = x_finalize_end_of_turn__mutmut_2 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_3'] = x_finalize_end_of_turn__mutmut_3 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_4'] = x_finalize_end_of_turn__mutmut_4 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_5'] = x_finalize_end_of_turn__mutmut_5 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_6'] = x_finalize_end_of_turn__mutmut_6 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_7'] = x_finalize_end_of_turn__mutmut_7 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_8'] = x_finalize_end_of_turn__mutmut_8 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_9'] = x_finalize_end_of_turn__mutmut_9 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_10'] = x_finalize_end_of_turn__mutmut_10 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_11'] = x_finalize_end_of_turn__mutmut_11 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_12'] = x_finalize_end_of_turn__mutmut_12 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_13'] = x_finalize_end_of_turn__mutmut_13 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_14'] = x_finalize_end_of_turn__mutmut_14 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_15'] = x_finalize_end_of_turn__mutmut_15 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_16'] = x_finalize_end_of_turn__mutmut_16 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_17'] = x_finalize_end_of_turn__mutmut_17 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_18'] = x_finalize_end_of_turn__mutmut_18 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_19'] = x_finalize_end_of_turn__mutmut_19 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_20'] = x_finalize_end_of_turn__mutmut_20 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_21'] = x_finalize_end_of_turn__mutmut_21 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_22'] = x_finalize_end_of_turn__mutmut_22 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_23'] = x_finalize_end_of_turn__mutmut_23 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_24'] = x_finalize_end_of_turn__mutmut_24 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_25'] = x_finalize_end_of_turn__mutmut_25 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_26'] = x_finalize_end_of_turn__mutmut_26 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_27'] = x_finalize_end_of_turn__mutmut_27 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_28'] = x_finalize_end_of_turn__mutmut_28 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_29'] = x_finalize_end_of_turn__mutmut_29 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_30'] = x_finalize_end_of_turn__mutmut_30 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_31'] = x_finalize_end_of_turn__mutmut_31 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_32'] = x_finalize_end_of_turn__mutmut_32 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_33'] = x_finalize_end_of_turn__mutmut_33 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_34'] = x_finalize_end_of_turn__mutmut_34 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_35'] = x_finalize_end_of_turn__mutmut_35 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_36'] = x_finalize_end_of_turn__mutmut_36 # type: ignore # mutmut generated
mutants_x_finalize_end_of_turn__mutmut['x_finalize_end_of_turn__mutmut_37'] = x_finalize_end_of_turn__mutmut_37 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_replace_participant_profile__mutmut)
def replace_participant_profile(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_orig(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_1(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = None
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_2(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next(None, None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_3(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next(None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_4(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), )
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_5(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id != actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_6(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is not None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_7(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = None
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_8(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update=None, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_9(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=None)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_10(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_11(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, )
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_12(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"XXnpc_profileXX": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_13(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"NPC_PROFILE": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_14(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=False)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_15(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update=None,
        deep=True,
    )


def x_replace_participant_profile__mutmut_16(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=None,
    )


def x_replace_participant_profile__mutmut_17(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        deep=True,
    )


def x_replace_participant_profile__mutmut_18(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        )


def x_replace_participant_profile__mutmut_19(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "XXparticipantsXX": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_20(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "PARTICIPANTS": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_21(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if (item.id == actor_id) and False else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_22(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if (item.id == actor_id) or True else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_23(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id != actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_24(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=None)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_25(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=False)
                for item in encounter.participants
            ]
        },
        deep=True,
    )


def x_replace_participant_profile__mutmut_26(
    encounter: EncounterState,
    actor_id: str,
    profile: NPCProfile,
) -> EncounterState:
    participant = next((item for item in encounter.participants if item.id == actor_id), None)
    if participant is None:
        return encounter
    updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
    return encounter.model_copy(
        update={
            "participants": [
                updated if item.id == actor_id else item.model_copy(deep=True)
                for item in encounter.participants
            ]
        },
        deep=False,
    )

mutants_x_replace_participant_profile__mutmut['_mutmut_orig'] = x_replace_participant_profile__mutmut_orig # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_1'] = x_replace_participant_profile__mutmut_1 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_2'] = x_replace_participant_profile__mutmut_2 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_3'] = x_replace_participant_profile__mutmut_3 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_4'] = x_replace_participant_profile__mutmut_4 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_5'] = x_replace_participant_profile__mutmut_5 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_6'] = x_replace_participant_profile__mutmut_6 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_7'] = x_replace_participant_profile__mutmut_7 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_8'] = x_replace_participant_profile__mutmut_8 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_9'] = x_replace_participant_profile__mutmut_9 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_10'] = x_replace_participant_profile__mutmut_10 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_11'] = x_replace_participant_profile__mutmut_11 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_12'] = x_replace_participant_profile__mutmut_12 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_13'] = x_replace_participant_profile__mutmut_13 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_14'] = x_replace_participant_profile__mutmut_14 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_15'] = x_replace_participant_profile__mutmut_15 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_16'] = x_replace_participant_profile__mutmut_16 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_17'] = x_replace_participant_profile__mutmut_17 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_18'] = x_replace_participant_profile__mutmut_18 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_19'] = x_replace_participant_profile__mutmut_19 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_20'] = x_replace_participant_profile__mutmut_20 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_21'] = x_replace_participant_profile__mutmut_21 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_22'] = x_replace_participant_profile__mutmut_22 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_23'] = x_replace_participant_profile__mutmut_23 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_24'] = x_replace_participant_profile__mutmut_24 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_25'] = x_replace_participant_profile__mutmut_25 # type: ignore # mutmut generated
mutants_x_replace_participant_profile__mutmut['x_replace_participant_profile__mutmut_26'] = x_replace_participant_profile__mutmut_26 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_validate_pending_damage__mutmut)
def validate_pending_damage(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_orig(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_1(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(None) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_2(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) == {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_3(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"XXkindXX", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_4(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"KIND", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_5(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "XXamountXX", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_6(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "AMOUNT", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_7(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "XXtarget_idXX"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_8(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "TARGET_ID"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_9(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError(None)
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_10(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("XXinvalid pending attack effectXX")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_11(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("INVALID PENDING ATTACK EFFECT")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_12(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get(None) != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_13(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("XXkindXX") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_14(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("KIND") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_15(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") == "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_16(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "XXcombat.damageXX":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_17(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "COMBAT.DAMAGE":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_18(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError(None)

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_19(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("XXunsupported pending effectXX")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_20(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("UNSUPPORTED PENDING EFFECT")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_21(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = None
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_22(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get(None)
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_23(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("XXamountXX")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_24(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("AMOUNT")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_25(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = None
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_26(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get(None)
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_27(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("XXtarget_idXX")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_28(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("TARGET_ID")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_29(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) and not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_30(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) and not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_31(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_32(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_33(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 2 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_34(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 < amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_35(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount < 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_36(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 1000:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_37(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError(None)
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_38(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("XXDamage must be a positive integer.XX")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_39(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_40(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("DAMAGE MUST BE A POSITIVE INTEGER.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_41(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) and not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_42(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_43(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_44(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError(None)

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_45(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("XXTarget not foundXX")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_46(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_47(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("TARGET NOT FOUND")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_48(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = None
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_49(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        None,
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_50(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_51(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_52(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id != target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_53(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is not None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_54(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError(None)

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_55(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("XXTarget not foundXX")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_56(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("target not found")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_57(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("TARGET NOT FOUND")

    return DamageCommand(amount=amount, participant_id=target_id)


def x_validate_pending_damage__mutmut_58(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=None, participant_id=target_id)


def x_validate_pending_damage__mutmut_59(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, participant_id=None)


def x_validate_pending_damage__mutmut_60(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(participant_id=target_id)


def x_validate_pending_damage__mutmut_61(
    effect: dict[str, Any],
    encounter: EncounterState,
) -> DamageCommand:
    if set(effect) != {"kind", "amount", "target_id"}:
        raise ActionEconomyError("invalid pending attack effect")
    if effect.get("kind") != "combat.damage":
        raise ActionEconomyError("unsupported pending effect")

    amount = effect.get("amount")
    target_id = effect.get("target_id")
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
        raise ActionEconomyError("Damage must be a positive integer.")
    if not isinstance(target_id, str) or not target_id:
        raise ActionEconomyError("Target not found")

    target = next(
        (participant for participant in encounter.participants if participant.id == target_id),
        None,
    )
    if target is None:
        raise ActionEconomyError("Target not found")

    return DamageCommand(amount=amount, )

mutants_x_validate_pending_damage__mutmut['_mutmut_orig'] = x_validate_pending_damage__mutmut_orig # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_1'] = x_validate_pending_damage__mutmut_1 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_2'] = x_validate_pending_damage__mutmut_2 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_3'] = x_validate_pending_damage__mutmut_3 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_4'] = x_validate_pending_damage__mutmut_4 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_5'] = x_validate_pending_damage__mutmut_5 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_6'] = x_validate_pending_damage__mutmut_6 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_7'] = x_validate_pending_damage__mutmut_7 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_8'] = x_validate_pending_damage__mutmut_8 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_9'] = x_validate_pending_damage__mutmut_9 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_10'] = x_validate_pending_damage__mutmut_10 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_11'] = x_validate_pending_damage__mutmut_11 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_12'] = x_validate_pending_damage__mutmut_12 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_13'] = x_validate_pending_damage__mutmut_13 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_14'] = x_validate_pending_damage__mutmut_14 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_15'] = x_validate_pending_damage__mutmut_15 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_16'] = x_validate_pending_damage__mutmut_16 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_17'] = x_validate_pending_damage__mutmut_17 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_18'] = x_validate_pending_damage__mutmut_18 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_19'] = x_validate_pending_damage__mutmut_19 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_20'] = x_validate_pending_damage__mutmut_20 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_21'] = x_validate_pending_damage__mutmut_21 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_22'] = x_validate_pending_damage__mutmut_22 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_23'] = x_validate_pending_damage__mutmut_23 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_24'] = x_validate_pending_damage__mutmut_24 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_25'] = x_validate_pending_damage__mutmut_25 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_26'] = x_validate_pending_damage__mutmut_26 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_27'] = x_validate_pending_damage__mutmut_27 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_28'] = x_validate_pending_damage__mutmut_28 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_29'] = x_validate_pending_damage__mutmut_29 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_30'] = x_validate_pending_damage__mutmut_30 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_31'] = x_validate_pending_damage__mutmut_31 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_32'] = x_validate_pending_damage__mutmut_32 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_33'] = x_validate_pending_damage__mutmut_33 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_34'] = x_validate_pending_damage__mutmut_34 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_35'] = x_validate_pending_damage__mutmut_35 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_36'] = x_validate_pending_damage__mutmut_36 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_37'] = x_validate_pending_damage__mutmut_37 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_38'] = x_validate_pending_damage__mutmut_38 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_39'] = x_validate_pending_damage__mutmut_39 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_40'] = x_validate_pending_damage__mutmut_40 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_41'] = x_validate_pending_damage__mutmut_41 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_42'] = x_validate_pending_damage__mutmut_42 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_43'] = x_validate_pending_damage__mutmut_43 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_44'] = x_validate_pending_damage__mutmut_44 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_45'] = x_validate_pending_damage__mutmut_45 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_46'] = x_validate_pending_damage__mutmut_46 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_47'] = x_validate_pending_damage__mutmut_47 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_48'] = x_validate_pending_damage__mutmut_48 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_49'] = x_validate_pending_damage__mutmut_49 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_50'] = x_validate_pending_damage__mutmut_50 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_51'] = x_validate_pending_damage__mutmut_51 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_52'] = x_validate_pending_damage__mutmut_52 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_53'] = x_validate_pending_damage__mutmut_53 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_54'] = x_validate_pending_damage__mutmut_54 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_55'] = x_validate_pending_damage__mutmut_55 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_56'] = x_validate_pending_damage__mutmut_56 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_57'] = x_validate_pending_damage__mutmut_57 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_58'] = x_validate_pending_damage__mutmut_58 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_59'] = x_validate_pending_damage__mutmut_59 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_60'] = x_validate_pending_damage__mutmut_60 # type: ignore # mutmut generated
mutants_x_validate_pending_damage__mutmut['x_validate_pending_damage__mutmut_61'] = x_validate_pending_damage__mutmut_61 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_apply_pending_effects__mutmut)
def apply_pending_effects(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_orig(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_1(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = None
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_2(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=None)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_3(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=False)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_4(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_5(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if (character is not None) and False else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_6(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if (character is not None) or True else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_7(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=None) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_8(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=False) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_9(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_10(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = None
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_11(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(None, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_12(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, None)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_13(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_14(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, )
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_15(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = None
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_16(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            None
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_17(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id != command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_18(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is not None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_19(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError(None)
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_20(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("XXLinked participant character is missingXX")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_21(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_22(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("LINKED PARTICIPANT CHARACTER IS MISSING")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_23(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = None
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_24(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                None
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_25(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode=None)
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_26(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(None, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_27(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, None).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_28(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_29(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, ).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_30(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="XXjsonXX")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_31(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="JSON")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_32(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = None
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_33(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "XXhp_currentXX": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_34(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "HP_CURRENT": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_35(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "XXhp_maxXX": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_36(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "HP_MAX": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_37(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "XXconditionsXX": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_38(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "CONDITIONS": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_39(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = None

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_40(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "XXhp_currentXX": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_41(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "HP_CURRENT": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_42(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(None, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_43(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, None),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_44(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_45(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, ),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_46(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(1, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_47(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current + command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_48(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = None
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_49(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=None, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_50(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=None)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_51(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_52(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, )
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_53(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=False)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_54(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = None

    return copied, changed_character


def x_apply_pending_effects__mutmut_55(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            None
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_56(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode=None)
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_57(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update=None,
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_58(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=None,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_59(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_60(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_61(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "XXparticipantsXX": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_62(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "PARTICIPANTS": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_63(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if (item.id == command.participant_id) and False else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_64(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if (item.id == command.participant_id) or True else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_65(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id != command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_66(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=None)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_67(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=False)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_68(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=False,
            ).model_dump(mode="json")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_69(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="XXjsonXX")
        )

    return copied, changed_character


def x_apply_pending_effects__mutmut_70(
    encounter: EncounterState,
    character: Character | None,
    effects: list[dict[str, Any]],
) -> tuple[EncounterState, Character | None]:
    copied = encounter.model_copy(deep=True)
    changed_character = character.model_copy(deep=True) if character is not None else None

    for effect in effects:
        command = validate_pending_damage(effect, copied)
        participant = next(
            item for item in copied.participants if item.id == command.participant_id
        )
        if participant.character_link:
            if changed_character is None:
                raise ActionEconomyError("Linked participant character is missing")
            changed_character = Character.model_validate(
                apply_damage(changed_character, command).model_dump(mode="json")
            )
            participant_updates: dict[str, Any] = {
                "hp_current": changed_character.hit_points.current,
                "hp_max": changed_character.hit_points.maximum,
                "conditions": changed_character.conditions,
            }
        else:
            participant_updates = {
                "hp_current": max(0, participant.hp_current - command.amount),
            }

        updated = participant.model_copy(update=participant_updates, deep=True)
        copied = EncounterState.model_validate(
            copied.model_copy(
                update={
                    "participants": [
                        updated if item.id == command.participant_id else item.model_copy(deep=True)
                        for item in copied.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="JSON")
        )

    return copied, changed_character

mutants_x_apply_pending_effects__mutmut['_mutmut_orig'] = x_apply_pending_effects__mutmut_orig # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_1'] = x_apply_pending_effects__mutmut_1 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_2'] = x_apply_pending_effects__mutmut_2 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_3'] = x_apply_pending_effects__mutmut_3 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_4'] = x_apply_pending_effects__mutmut_4 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_5'] = x_apply_pending_effects__mutmut_5 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_6'] = x_apply_pending_effects__mutmut_6 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_7'] = x_apply_pending_effects__mutmut_7 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_8'] = x_apply_pending_effects__mutmut_8 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_9'] = x_apply_pending_effects__mutmut_9 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_10'] = x_apply_pending_effects__mutmut_10 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_11'] = x_apply_pending_effects__mutmut_11 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_12'] = x_apply_pending_effects__mutmut_12 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_13'] = x_apply_pending_effects__mutmut_13 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_14'] = x_apply_pending_effects__mutmut_14 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_15'] = x_apply_pending_effects__mutmut_15 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_16'] = x_apply_pending_effects__mutmut_16 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_17'] = x_apply_pending_effects__mutmut_17 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_18'] = x_apply_pending_effects__mutmut_18 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_19'] = x_apply_pending_effects__mutmut_19 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_20'] = x_apply_pending_effects__mutmut_20 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_21'] = x_apply_pending_effects__mutmut_21 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_22'] = x_apply_pending_effects__mutmut_22 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_23'] = x_apply_pending_effects__mutmut_23 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_24'] = x_apply_pending_effects__mutmut_24 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_25'] = x_apply_pending_effects__mutmut_25 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_26'] = x_apply_pending_effects__mutmut_26 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_27'] = x_apply_pending_effects__mutmut_27 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_28'] = x_apply_pending_effects__mutmut_28 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_29'] = x_apply_pending_effects__mutmut_29 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_30'] = x_apply_pending_effects__mutmut_30 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_31'] = x_apply_pending_effects__mutmut_31 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_32'] = x_apply_pending_effects__mutmut_32 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_33'] = x_apply_pending_effects__mutmut_33 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_34'] = x_apply_pending_effects__mutmut_34 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_35'] = x_apply_pending_effects__mutmut_35 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_36'] = x_apply_pending_effects__mutmut_36 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_37'] = x_apply_pending_effects__mutmut_37 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_38'] = x_apply_pending_effects__mutmut_38 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_39'] = x_apply_pending_effects__mutmut_39 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_40'] = x_apply_pending_effects__mutmut_40 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_41'] = x_apply_pending_effects__mutmut_41 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_42'] = x_apply_pending_effects__mutmut_42 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_43'] = x_apply_pending_effects__mutmut_43 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_44'] = x_apply_pending_effects__mutmut_44 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_45'] = x_apply_pending_effects__mutmut_45 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_46'] = x_apply_pending_effects__mutmut_46 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_47'] = x_apply_pending_effects__mutmut_47 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_48'] = x_apply_pending_effects__mutmut_48 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_49'] = x_apply_pending_effects__mutmut_49 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_50'] = x_apply_pending_effects__mutmut_50 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_51'] = x_apply_pending_effects__mutmut_51 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_52'] = x_apply_pending_effects__mutmut_52 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_53'] = x_apply_pending_effects__mutmut_53 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_54'] = x_apply_pending_effects__mutmut_54 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_55'] = x_apply_pending_effects__mutmut_55 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_56'] = x_apply_pending_effects__mutmut_56 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_57'] = x_apply_pending_effects__mutmut_57 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_58'] = x_apply_pending_effects__mutmut_58 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_59'] = x_apply_pending_effects__mutmut_59 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_60'] = x_apply_pending_effects__mutmut_60 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_61'] = x_apply_pending_effects__mutmut_61 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_62'] = x_apply_pending_effects__mutmut_62 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_63'] = x_apply_pending_effects__mutmut_63 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_64'] = x_apply_pending_effects__mutmut_64 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_65'] = x_apply_pending_effects__mutmut_65 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_66'] = x_apply_pending_effects__mutmut_66 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_67'] = x_apply_pending_effects__mutmut_67 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_68'] = x_apply_pending_effects__mutmut_68 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_69'] = x_apply_pending_effects__mutmut_69 # type: ignore # mutmut generated
mutants_x_apply_pending_effects__mutmut['x_apply_pending_effects__mutmut_70'] = x_apply_pending_effects__mutmut_70 # type: ignore # mutmut generated
