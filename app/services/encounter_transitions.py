from app.models.encounter import CombatParticipant, EncounterState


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
