import pytest

from app.services.encounter_service import EncounterError, EncounterService


@pytest.fixture
def service(session_store):
    session_store.create_session(
        "s1",
        character={
            "identity": {"name": "Aria"},
            "hit_points": {"current": 9, "maximum": 10},
            "conditions": ["Inspired"],
        },
    )
    return EncounterService(session_store)


def player(**overrides):
    values = {
        "name": "Aria",
        "side": "player",
        "initiative": 18,
        "hp_current": 9,
        "hp_max": 10,
        "conditions": ["Inspired"],
        "character_link": True,
    }
    values.update(overrides)
    return values


def goblin(**overrides):
    values = {
        "name": "Goblin",
        "side": "hostile",
        "initiative": 12,
        "hp_current": 7,
        "hp_max": 7,
        "conditions": [],
        "character_link": False,
    }
    values.update(overrides)
    return values


def test_start_get_and_advance(service):
    started = service.start("s1", [goblin(), player()])

    assert [p["name"] for p in started["participants"]] == ["Aria", "Goblin"]
    assert started["active_participant_id"] == started["participants"][0]["id"]

    advanced = service.advance("s1")
    assert advanced["active_participant_id"] == advanced["participants"][1]["id"]
    wrapped = service.advance("s1")
    assert wrapped["round"] == 2
    assert wrapped["active_participant_id"] == wrapped["participants"][0]["id"]


def test_npc_profile_round_trips_and_drives_recharge(service):
    npc_profile = {
        "abilities": {"strength": 18},
        "combat_stats": {"speed_walk": 40},
    }
    started = service.start("s1", [player(), goblin(npc_profile=npc_profile)])

    goblin_value = next(item for item in started["participants"] if not item["character_link"])
    assert goblin_value["npc_profile"]["abilities"]["strength"] == 18

    advanced = service.advance("s1")
    goblin_value = next(item for item in advanced["participants"] if not item["character_link"])
    assert goblin_value["npc_profile"]["combat_stats"]["speed_walk"] == 40
    assert advanced["actor_economies"][goblin_value["id"]]["movement"]["walk_remaining"] == 40


def test_start_active_returns_400_and_missing_get_returns_404(session_store):
    service = EncounterService(session_store)
    session_store.create_session("s-empty")

    with pytest.raises(EncounterError) as error:
        service.get("s-empty")
    assert error.value.status_code == 404

    service.start("s-empty", [goblin()])
    with pytest.raises(EncounterError) as error:
        service.start("s-empty", [goblin()])
    assert error.value.status_code == 400


def test_duplicate_character_links_are_a_bad_request(service):
    with pytest.raises(EncounterError) as error:
        service.start(
            "s1",
            [player(), player(name="Aria copy")],
        )

    assert error.value.status_code == 400


def test_advance_does_not_rewrite_character_from_stale_encounter(service, session_store):
    stale = service.start("s1", [player(), goblin()])
    stale["participants"][0]["hp_current"] = 1
    session_store.save_encounter("s1", stale)

    service.advance("s1")

    assert session_store.get_character("s1")["hit_points"]["current"] == 9


def test_remove_unknown_and_end(service):
    encounter = service.start("s1", [player(), goblin()])

    with pytest.raises(EncounterError) as error:
        service.remove_participant("s1", "missing")
    assert error.value.status_code == 404

    service.end("s1")
    with pytest.raises(EncounterError):
        service.get("s1")
    assert encounter["active"] is True
