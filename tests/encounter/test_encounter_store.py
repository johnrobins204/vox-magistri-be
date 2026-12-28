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


def test_regular_encounter_save_does_not_clobber_character(session_store):
    session_store.create_session(
        "s1",
        character={
            "identity": {"name": "Aria"},
            "hit_points": {"current": 10, "maximum": 10, "temporary": 0},
            "conditions": [],
        },
    )

    session_store.save_encounter("s1", _encounter(linked=True))

    assert session_store.get_character("s1")["hit_points"]["current"] == 10
    assert session_store.get_character("s1")["conditions"] == []


def test_unlinked_participant_does_not_change_character(session_store):
    character = {
        "identity": {"name": "Aria"},
        "hit_points": {"current": 10, "maximum": 10, "temporary": 0},
        "conditions": [],
    }
    session_store.create_session("s1", character=character)

    session_store.save_encounter("s1", _encounter(linked=False))

    stored = session_store.get_character("s1")
    assert stored["identity"]["name"] == character["identity"]["name"]
    assert stored["hit_points"]["current"] == character["hit_points"]["current"]
    assert stored["conditions"] == character["conditions"]
def test_get_encounter_returns_none_when_unset(session_store):
    session_store.create_session("s1")

    assert session_store.get_encounter("s1") is None


def test_get_encounter_raises_key_error_for_missing_session(session_store):
    with pytest.raises(KeyError, match="missing"):
        session_store.get_encounter("missing")
