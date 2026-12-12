"""Pure action-economy plan and budget transitions."""

from __future__ import annotations

from app.models.action_economy import ParticipantEconomyState
from app.models.base import DomainInvariantError
from app.models.encounter import EncounterState
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class ActionEconomyError(DomainInvariantError):
    """A plan or state is illegal for the server-owned action economy."""
mutants_x_get_actor_economy__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_get_actor_economy__mutmut)
def get_actor_economy(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id not in encounter.actor_economies:
        raise ActionEconomyError("unknown actor economy state")
    return encounter.actor_economies[actor_id]


def x_get_actor_economy__mutmut_orig(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id not in encounter.actor_economies:
        raise ActionEconomyError("unknown actor economy state")
    return encounter.actor_economies[actor_id]


def x_get_actor_economy__mutmut_1(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id in encounter.actor_economies:
        raise ActionEconomyError("unknown actor economy state")
    return encounter.actor_economies[actor_id]


def x_get_actor_economy__mutmut_2(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id not in encounter.actor_economies:
        raise ActionEconomyError(None)
    return encounter.actor_economies[actor_id]


def x_get_actor_economy__mutmut_3(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id not in encounter.actor_economies:
        raise ActionEconomyError("XXunknown actor economy stateXX")
    return encounter.actor_economies[actor_id]


def x_get_actor_economy__mutmut_4(
    encounter: EncounterState,
    actor_id: str,
) -> ParticipantEconomyState:
    if actor_id not in encounter.actor_economies:
        raise ActionEconomyError("UNKNOWN ACTOR ECONOMY STATE")
    return encounter.actor_economies[actor_id]

mutants_x_get_actor_economy__mutmut['_mutmut_orig'] = x_get_actor_economy__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_actor_economy__mutmut['x_get_actor_economy__mutmut_1'] = x_get_actor_economy__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_actor_economy__mutmut['x_get_actor_economy__mutmut_2'] = x_get_actor_economy__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_actor_economy__mutmut['x_get_actor_economy__mutmut_3'] = x_get_actor_economy__mutmut_3 # type: ignore # mutmut generated
mutants_x_get_actor_economy__mutmut['x_get_actor_economy__mutmut_4'] = x_get_actor_economy__mutmut_4 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_spend_movement__mutmut)
def spend_movement(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_orig(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_1(state: ParticipantEconomyState, distance: int) -> None:
    remaining = None
    if remaining < distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_2(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining <= distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_3(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError(None)
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_4(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("XXmovement budget exceededXX")
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_5(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("MOVEMENT BUDGET EXCEEDED")
    state.movement.walk_remaining = remaining - distance


def x_spend_movement__mutmut_6(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = None


def x_spend_movement__mutmut_7(state: ParticipantEconomyState, distance: int) -> None:
    remaining = state.movement.walk_remaining
    if remaining < distance:
        raise ActionEconomyError("movement budget exceeded")
    state.movement.walk_remaining = remaining + distance

mutants_x_spend_movement__mutmut['_mutmut_orig'] = x_spend_movement__mutmut_orig # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_1'] = x_spend_movement__mutmut_1 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_2'] = x_spend_movement__mutmut_2 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_3'] = x_spend_movement__mutmut_3 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_4'] = x_spend_movement__mutmut_4 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_5'] = x_spend_movement__mutmut_5 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_6'] = x_spend_movement__mutmut_6 # type: ignore # mutmut generated
mutants_x_spend_movement__mutmut['x_spend_movement__mutmut_7'] = x_spend_movement__mutmut_7 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_spend_finite__mutmut)
def spend_finite(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_orig(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_1(state: ParticipantEconomyState, kind: str) -> None:
    field = None
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_2(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = None
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_3(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(None, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_4(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, None)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_5(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_6(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, )
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_7(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining <= 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_8(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 2:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_9(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(None)
    setattr(state.finite, field, remaining - 1)


def x_spend_finite__mutmut_10(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(None, field, remaining - 1)


def x_spend_finite__mutmut_11(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, None, remaining - 1)


def x_spend_finite__mutmut_12(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, None)


def x_spend_finite__mutmut_13(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(field, remaining - 1)


def x_spend_finite__mutmut_14(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, remaining - 1)


def x_spend_finite__mutmut_15(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, )


def x_spend_finite__mutmut_16(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining + 1)


def x_spend_finite__mutmut_17(state: ParticipantEconomyState, kind: str) -> None:
    field = f"{kind}_remaining"
    remaining = getattr(state.finite, field)
    if remaining < 1:
        raise ActionEconomyError(f"{kind} budget exhausted")
    setattr(state.finite, field, remaining - 2)

mutants_x_spend_finite__mutmut['_mutmut_orig'] = x_spend_finite__mutmut_orig # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_1'] = x_spend_finite__mutmut_1 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_2'] = x_spend_finite__mutmut_2 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_3'] = x_spend_finite__mutmut_3 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_4'] = x_spend_finite__mutmut_4 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_5'] = x_spend_finite__mutmut_5 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_6'] = x_spend_finite__mutmut_6 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_7'] = x_spend_finite__mutmut_7 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_8'] = x_spend_finite__mutmut_8 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_9'] = x_spend_finite__mutmut_9 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_10'] = x_spend_finite__mutmut_10 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_11'] = x_spend_finite__mutmut_11 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_12'] = x_spend_finite__mutmut_12 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_13'] = x_spend_finite__mutmut_13 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_14'] = x_spend_finite__mutmut_14 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_15'] = x_spend_finite__mutmut_15 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_16'] = x_spend_finite__mutmut_16 # type: ignore # mutmut generated
mutants_x_spend_finite__mutmut['x_spend_finite__mutmut_17'] = x_spend_finite__mutmut_17 # type: ignore # mutmut generated
mutants_x_require_active_actor__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_require_active_actor__mutmut)
def require_active_actor(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError("actor is not the active participant")


def x_require_active_actor__mutmut_orig(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError("actor is not the active participant")


def x_require_active_actor__mutmut_1(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError("actor is not the active participant")


def x_require_active_actor__mutmut_2(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError(None)


def x_require_active_actor__mutmut_3(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError("XXactor is not the active participantXX")


def x_require_active_actor__mutmut_4(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError("ACTOR IS NOT THE ACTIVE PARTICIPANT")

mutants_x_require_active_actor__mutmut['_mutmut_orig'] = x_require_active_actor__mutmut_orig # type: ignore # mutmut generated
mutants_x_require_active_actor__mutmut['x_require_active_actor__mutmut_1'] = x_require_active_actor__mutmut_1 # type: ignore # mutmut generated
mutants_x_require_active_actor__mutmut['x_require_active_actor__mutmut_2'] = x_require_active_actor__mutmut_2 # type: ignore # mutmut generated
mutants_x_require_active_actor__mutmut['x_require_active_actor__mutmut_3'] = x_require_active_actor__mutmut_3 # type: ignore # mutmut generated
mutants_x_require_active_actor__mutmut['x_require_active_actor__mutmut_4'] = x_require_active_actor__mutmut_4 # type: ignore # mutmut generated
mutants_x_require_off_turn_reaction__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_require_off_turn_reaction__mutmut)
def require_off_turn_reaction(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError("reaction is not allowed while the actor is active")


def x_require_off_turn_reaction__mutmut_orig(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError("reaction is not allowed while the actor is active")


def x_require_off_turn_reaction__mutmut_1(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id != actor_id:
        raise ActionEconomyError("reaction is not allowed while the actor is active")


def x_require_off_turn_reaction__mutmut_2(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError(None)


def x_require_off_turn_reaction__mutmut_3(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError("XXreaction is not allowed while the actor is activeXX")


def x_require_off_turn_reaction__mutmut_4(encounter: EncounterState, actor_id: str) -> None:
    if encounter.active_participant_id == actor_id:
        raise ActionEconomyError("REACTION IS NOT ALLOWED WHILE THE ACTOR IS ACTIVE")

mutants_x_require_off_turn_reaction__mutmut['_mutmut_orig'] = x_require_off_turn_reaction__mutmut_orig # type: ignore # mutmut generated
mutants_x_require_off_turn_reaction__mutmut['x_require_off_turn_reaction__mutmut_1'] = x_require_off_turn_reaction__mutmut_1 # type: ignore # mutmut generated
mutants_x_require_off_turn_reaction__mutmut['x_require_off_turn_reaction__mutmut_2'] = x_require_off_turn_reaction__mutmut_2 # type: ignore # mutmut generated
mutants_x_require_off_turn_reaction__mutmut['x_require_off_turn_reaction__mutmut_3'] = x_require_off_turn_reaction__mutmut_3 # type: ignore # mutmut generated
mutants_x_require_off_turn_reaction__mutmut['x_require_off_turn_reaction__mutmut_4'] = x_require_off_turn_reaction__mutmut_4 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_apply_step__mutmut)
def apply_step(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_orig(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_1(state: ParticipantEconomyState, kind: str, distance: int = 1) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_2(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind != "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_3(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "XXmoveXX":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_4(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "MOVE":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_5(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(None, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_6(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, None)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_7(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_8(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, )
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_9(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind not in ("action", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_10(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("XXactionXX", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_11(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("ACTION", "bonus", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_12(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "XXbonusXX", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_13(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "BONUS", "reaction"):
        spend_finite(state, kind)


def x_apply_step__mutmut_14(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "XXreactionXX"):
        spend_finite(state, kind)


def x_apply_step__mutmut_15(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "REACTION"):
        spend_finite(state, kind)


def x_apply_step__mutmut_16(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(None, kind)


def x_apply_step__mutmut_17(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, None)


def x_apply_step__mutmut_18(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(kind)


def x_apply_step__mutmut_19(state: ParticipantEconomyState, kind: str, distance: int = 0) -> None:
    if kind == "move":
        spend_movement(state, distance)
    elif kind in ("action", "bonus", "reaction"):
        spend_finite(state, )

mutants_x_apply_step__mutmut['_mutmut_orig'] = x_apply_step__mutmut_orig # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_1'] = x_apply_step__mutmut_1 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_2'] = x_apply_step__mutmut_2 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_3'] = x_apply_step__mutmut_3 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_4'] = x_apply_step__mutmut_4 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_5'] = x_apply_step__mutmut_5 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_6'] = x_apply_step__mutmut_6 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_7'] = x_apply_step__mutmut_7 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_8'] = x_apply_step__mutmut_8 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_9'] = x_apply_step__mutmut_9 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_10'] = x_apply_step__mutmut_10 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_11'] = x_apply_step__mutmut_11 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_12'] = x_apply_step__mutmut_12 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_13'] = x_apply_step__mutmut_13 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_14'] = x_apply_step__mutmut_14 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_15'] = x_apply_step__mutmut_15 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_16'] = x_apply_step__mutmut_16 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_17'] = x_apply_step__mutmut_17 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_18'] = x_apply_step__mutmut_18 # type: ignore # mutmut generated
mutants_x_apply_step__mutmut['x_apply_step__mutmut_19'] = x_apply_step__mutmut_19 # type: ignore # mutmut generated
