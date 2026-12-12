"""Pure action-economy plan and budget transitions."""

from __future__ import annotations

from app.models.action_economy import ParticipantEconomyState
from app.models.base import DomainInvariantError
from app.models.encounter import EncounterState


class ActionEconomyError(DomainInvariantError):
    """A plan or state is illegal for the server-owned action economy."""


def get_actor_economy(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id not in encounter.actor_economies:
        raise ActionEconomyError("unknown actor economy state")
    return encounter.actor_economies[actor_id]


def spend_movement(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = remaining - distance


def spend_finite(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def require_active_actor(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError("actor is not the active participant")


def require_off_turn_reaction(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError("reaction is not allowed while the actor is active")


def apply_step(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)
