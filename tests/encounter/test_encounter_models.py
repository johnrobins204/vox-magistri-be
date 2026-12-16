import pytest
from pydantic import ValidationError

from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.v1 import EncounterParticipantIn
from app.type_defs import CombatSide


def participant(participant_id="p1", **overrides):
    values = {
        "id": participant_id,
        "name": "Goblin",
        "side": CombatSide.HOSTILE,
        "initiative": 12,
        "hp_current": 7,
        "hp_max": 7,
        "conditions": [],
    }
    values.update(overrides)
    return CombatParticipant(**values)


def test_combat_side_serializes_stably():
    value = EncounterParticipantIn(
        name="Aria",
        side=CombatSide.PLAYER,
        initiative=15,
        hp_current=10,
        hp_max=10,
    )

    assert value.model_dump(mode="json")["side"] == "player"


def test_participant_normalizes_conditions_and_rejects_invalid_hp():
    value = participant(conditions=[" Poisoned ", "poisoned", "", "Prone"])

    assert value.conditions == ["Poisoned", "Prone"]
    with pytest.raises(ValidationError):
        participant(hp_current=8, hp_max=7)
    with pytest.raises(ValidationError, match="list of strings"):
        participant(conditions="poisoned")
    with pytest.raises(ValidationError, match="only strings"):
        participant(conditions=[1])


def test_encounter_rejects_duplicate_ids_and_bad_active_id():
    with pytest.raises(ValidationError, match="unique"):
        EncounterState(participants=[participant(), participant()])
    with pytest.raises(ValidationError, match="active_participant_id"):
        EncounterState(
            participants=[participant()],
            active_participant_id="missing",
        )


def test_encounter_allows_only_one_linked_character():
    with pytest.raises(ValidationError, match="only one"):
        EncounterState(
            participants=[
                participant("p1", character_link=True),
                participant("p2", character_link=True),
            ],
            active_participant_id="p1",
        )
