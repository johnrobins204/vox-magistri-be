from app.models.encounter import CombatParticipant
from app.services.encounter_transitions import (
    advance_turn,
    remove_participant,
    start_encounter,
)


def participant(participant_id, initiative, order, name=None):
    return CombatParticipant(
        id=participant_id,
        name=name or participant_id,
        side="hostile",
        initiative=initiative,
        hp_current=10,
        hp_max=10,
        order=order,
    )


def test_start_orders_descending_with_stable_ties_without_mutating_input():
    participants = [
        participant("slow", 4, 0),
        participant("first", 12, 1),
        participant("second", 12, 2),
    ]

    encounter = start_encounter(participants)

    assert [p.id for p in encounter.participants] == ["first", "second", "slow"]
    assert encounter.active_participant_id == "first"
    assert encounter.round == 1
    assert [p.order for p in encounter.participants] == [0, 1, 2]
    assert [p.order for p in participants] == [0, 1, 2]


def test_advance_wraps_and_increments_round():
    encounter = start_encounter([participant("first", 20, 0), participant("second", 10, 1)])

    second = advance_turn(encounter)
    wrapped = advance_turn(second)

    assert encounter.active_participant_id == "first"
    assert second.active_participant_id == "second"
    assert second.round == 1
    assert wrapped.active_participant_id == "first"
    assert wrapped.round == 2


def test_remove_active_participant_selects_successor():
    encounter = start_encounter(
        [
            participant("first", 20, 0),
            participant("middle", 10, 1),
            participant("last", 1, 2),
        ]
    )
    advanced = advance_turn(encounter)

    removed = remove_participant(advanced, "middle")

    assert [p.id for p in removed.participants] == ["first", "last"]
    assert removed.active_participant_id == "last"
    assert removed.round == 1


def test_remove_last_active_participant_wraps_round():
    encounter = start_encounter(
        [
            participant("first", 20, 0),
            participant("last", 10, 1),
        ]
    )
    active_last = advance_turn(encounter)

    removed = remove_participant(active_last, "last")

    assert removed.active_participant_id == "first"
    assert removed.round == 2
