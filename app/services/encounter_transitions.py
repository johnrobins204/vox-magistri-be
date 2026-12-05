from app.models.conditions import normalize_conditions
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.mutations import (
    AddConditionCommand,
    DamageCommand,
    HealCommand,
    RemoveConditionCommand,
)


def order_participants(
    participants: list[CombatParticipant],
) -> list[CombatParticipant]:
    """Return participants by initiative, preserving creation order on ties."""
    ordered = sorted(
        (participant.model_copy(deep=True) for participant in participants),
        key=lambda participant: (-participant.initiative, participant.order),
    )
    return [
        participant.model_copy(update={"order": index}) for index, participant in enumerate(ordered)
    ]


def start_encounter(
    participants: list[CombatParticipant],
) -> EncounterState:
    """Create a round-one encounter with the first participant active."""
    ordered = order_participants(participants)
    return EncounterState(
        participants=ordered,
        active_participant_id=ordered[0].id,
    )


def advance_turn(encounter: EncounterState) -> EncounterState:
    """Advance one turn, incrementing the round after the final participant."""
    if not encounter.active:
        return encounter.model_copy(deep=True)
    ordered = order_participants(encounter.participants)
    active_ids = [participant.id for participant in ordered]
    current = active_ids.index(encounter.active_participant_id)
    next_index = (current + 1) % len(active_ids)
    return encounter.model_copy(
        deep=True,
        update={
            "round": encounter.round + (1 if next_index == 0 else 0),
            "active_participant_id": active_ids[next_index],
            "participants": ordered,
        },
    )


def remove_participant(
    encounter: EncounterState,
    participant_id: str,
) -> EncounterState:
    """Remove a participant and preserve a deterministic active turn."""
    ordered = order_participants(encounter.participants)
    if participant_id not in {participant.id for participant in ordered}:
        raise KeyError(participant_id)
    if len(ordered) == 1:
        return encounter.model_copy(
            deep=True,
            update={
                "active": False,
                "active_participant_id": None,
                "participants": [],
            },
        )
    active_index = next(
        index
        for index, participant in enumerate(ordered)
        if participant.id == encounter.active_participant_id
    )
    removed_index = next(
        index for index, participant in enumerate(ordered) if participant.id == participant_id
    )
    remaining = [participant for participant in ordered if participant.id != participant_id]
    if participant_id == encounter.active_participant_id:
        next_active = remaining[removed_index % len(remaining)].id
    elif removed_index < active_index:
        next_active = ordered[active_index].id
    else:
        next_active = encounter.active_participant_id
    return encounter.model_copy(
        deep=True,
        update={
            "round": encounter.round
            + (
                1
                if participant_id == encounter.active_participant_id
                and removed_index == len(ordered) - 1
                else 0
            ),
            "active_participant_id": next_active,
            "participants": order_participants(remaining),
        },
    )


def apply_combat_outcome(
    encounter: EncounterState,
    participant_id: str,
    command: DamageCommand | HealCommand | AddConditionCommand | RemoveConditionCommand,
) -> EncounterState:
    """Apply one named outcome to one copied encounter participant."""
    participant = next(
        (item for item in encounter.participants if item.id == participant_id),
        None,
    )
    if participant is None:
        raise KeyError(participant_id)

    changes: dict[str, object] = {}
    if isinstance(command, DamageCommand):
        changes["hp_current"] = max(0, participant.hp_current - command.amount)
    elif isinstance(command, HealCommand):
        changes["hp_current"] = min(participant.hp_max, participant.hp_current + command.amount)
    elif isinstance(command, AddConditionCommand):
        changes["conditions"] = normalize_conditions([*participant.conditions, command.condition])
        if len(changes["conditions"]) > 8:
            raise ValueError("A participant cannot have more than eight conditions")
    elif isinstance(command, RemoveConditionCommand):
        target = command.condition.casefold()
        changes["conditions"] = normalize_conditions(
            [condition for condition in participant.conditions if condition.casefold() != target]
        )

    changed = participant.model_copy(deep=True, update=changes)
    changed = CombatParticipant.model_validate(changed.model_dump(mode="json"))
    participants = [
        changed if item.id == participant_id else item.model_copy(deep=True)
        for item in encounter.participants
    ]
    return EncounterState.model_validate(
        encounter.model_copy(deep=True, update={"participants": participants}).model_dump(
            mode="json"
        )
    )
