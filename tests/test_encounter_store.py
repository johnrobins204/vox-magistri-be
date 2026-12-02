import pytest

from app.models.encounter import CombatParticipant, EncounterState


def _encounter(*, linked=False):
    participant = CombatParticipant(
        id="p1",
        name="Aria",
        side="player",
        initiative=16,
        hp_current=4,
        hp_max=10,
        conditions=["Poisoned"],
        character_link=linked,
    )
    return EncounterState(
        participants=[participant],
        active_participant_id="p1",
    ).model_dump(mode="json")


def test_encounter_round_trip_returns_fresh_dict(session_store):
    session_store.create_session("s1")

    saved = session_store.save_encounter("s1", _encounter())
    saved["participants"][0]["name"] = "changed"

    assert session_store.get_encounter("s1")["participants"][0]["name"] == "Aria"


def test_linked_player_updates_character_atomically(session_store):
    character = {
        "name": "Aria",
        "hp_current": 10,
        "hp_max": 10,
        "conditions": [],
    }
    session_store.create_session("s1", character=character)

    session_store.save_encounter("s1", _encounter(linked=True), sync_character=True)

    assert session_store.get_character("s1")["hp_current"] == 4
    assert session_store.get_character("s1")["conditions"] == ["Poisoned"]


def test_regular_encounter_save_does_not_clobber_character(session_store):
    session_store.create_session(
        "s1",
        character={
            "name": "Aria",
            "hp_current": 10,
            "hp_max": 10,
            "conditions": [],
        },
    )

    session_store.save_encounter("s1", _encounter(linked=True))

    assert session_store.get_character("s1")["hp_current"] == 10
    assert session_store.get_character("s1")["conditions"] == []


def test_unlinked_participant_does_not_change_character(session_store):
    character = {
        "name": "Aria",
        "hp_current": 10,
        "hp_max": 10,
        "conditions": [],
    }
    session_store.create_session("s1", character=character)

    session_store.save_encounter("s1", _encounter(linked=False))

    assert session_store.get_character("s1") == character


def test_linked_participant_requires_character(session_store):
    session_store.create_session("s1")

    with pytest.raises(ValueError, match="session character"):
        session_store.save_encounter(
            "s1",
            _encounter(linked=True),
            sync_character=True,
        )

    assert session_store.get_encounter("s1") is None
