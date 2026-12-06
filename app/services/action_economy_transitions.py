"""Pure action-economy plan and budget transitions."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from app.models.action_economy import ParticipantEconomyState
from app.models.base import DomainInvariantError


class ActionEconomyError(DomainInvariantError):
    """A plan or state is illegal for the server-owned action economy."""


def _copy_model_or_value(value: Any) -> Any:
    if hasattr(value, "model_copy"):
        return value.model_copy(deep=True)
    return deepcopy(value)


def get_actor_economy(encounter: Any, actor_id: str) -> ParticipantEconomyState:
    state = getattr(encounter, "actor_economies", None)
    if not isinstance(state, dict) or actor_id not in state:
        raise ActionEconomyError("unknown actor economy state")
    return state[actor_id]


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


def require_active_actor(encounter: Any, actor_id: str) -> None:
    if getattr(encounter, "active_participant_id", None) != actor_id:
        raise ActionEconomyError("actor is not the active participant")


def require_off_turn_reaction(encounter: Any, actor_id: str) -> None:
    if getattr(encounter, "active_participant_id", None) == actor_id:
        raise ActionEconomyError("reaction is not allowed while the actor is active")


def apply_step(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


ActionEconomyTransitionError = ActionEconomyError
