"""Pure state transitions, step type guards, and effect helpers for action economy."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Protocol, TypeGuard, runtime_checkable

from app.constants import RULES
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


def has_action_id(step: Any) -> TypeGuard[ActionIdStep]:
    return getattr(step, "kind", None) in ("action", "bonus", "reaction") and isinstance(
        getattr(step, "action_id", None), str
    )


def is_cast_step(step: Any) -> TypeGuard[SpellIdStep]:
    return isinstance(step, CastStep) or (
        getattr(step, "kind", None) == "cast" and isinstance(getattr(step, "spell_id", None), str)
    )


def is_resource_step(step: Any) -> TypeGuard[ResourceIdStep]:
    return getattr(step, "kind", None) == "resource" and isinstance(
        getattr(step, "resource_id", None), str
    )


def is_move_step(step: Any) -> TypeGuard[MoveDistanceStep]:
    return getattr(step, "kind", None) == "move" and isinstance(
        getattr(step, "distance_feet", None), int
    )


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
    if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= RULES.max_damage_amount:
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


@dataclass(frozen=True)
class _ExecutionEffectsRequest:
    actor_id: str
    pending_effects: list[dict[str, Any]]
    finalize: bool
    end_turn_requested: bool


def apply_execution_effects(  # noqa: PLR0913
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
    *,
    actor_id: str,
    pending_effects: list[dict[str, Any]],
    finalize: bool,
    end_turn_requested: bool,
) -> tuple[EncounterState, Character | None, NPCProfile | None]:
    """Apply one ordered end-turn and pending-effect phase to copied state."""
    req = _ExecutionEffectsRequest(
        actor_id=actor_id,
        pending_effects=pending_effects,
        finalize=finalize,
        end_turn_requested=end_turn_requested,
    )
    return _apply_execution_effects_with_request(encounter, character, npc_profile, req)


def _apply_execution_effects_with_request(
    encounter: EncounterState,
    character: Character | None,
    npc_profile: NPCProfile | None,
    req: _ExecutionEffectsRequest,
) -> tuple[EncounterState, Character | None, NPCProfile | None]:
    changed_encounter = encounter
    changed_character = character
    changed_npc = npc_profile
    if changed_npc is not None:
        changed_encounter = replace_participant_profile(
            changed_encounter,
            req.actor_id,
            changed_npc,
        )
    if req.finalize and req.end_turn_requested:
        changed_encounter, changed_character = finalize_end_of_turn(
            changed_encounter,
            changed_character,
            changed_npc,
        )
        if changed_npc is not None:
            participant = next(
                item for item in changed_encounter.participants if item.id == req.actor_id
            )
            changed_npc = participant.npc_profile
    if req.pending_effects:
        for effect in req.pending_effects:
            validate_pending_damage(effect, changed_encounter)
        changed_encounter, changed_character = apply_pending_effects(
            changed_encounter,
            changed_character,
            req.pending_effects,
        )
    return changed_encounter, changed_character, changed_npc
