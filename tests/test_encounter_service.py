import ast
import inspect
import textwrap

import pytest

from app.models.encounter import CombatParticipant, EncounterState
from app.services.encounter_service import EncounterError, EncounterService
from app.services.encounter_transitions import remove_participant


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


@pytest.mark.parametrize(
    ("active_name", "removed_name", "next_name", "expected_round"),
    [
        ("B", "B", "C", 1),
        ("C", "C", "A", 2),
        ("C", "B", "C", 1),
    ],
)
def test_remove_participant_prunes_economies_and_preserves_turn(
    service,
    active_name,
    removed_name,
    next_name,
    expected_round,
):
    started = service.start(
        "s1",
        [
            goblin(name="A", initiative=30),
            goblin(name="B", initiative=20),
            goblin(name="C", initiative=10),
        ],
    )
    by_name = {participant["name"]: participant for participant in started["participants"]}
    encounter = EncounterState.model_validate(
        {
            **started,
            "active_participant_id": by_name[active_name]["id"],
        }
    )

    changed = remove_participant(encounter, by_name[removed_name]["id"])
    revalidated = EncounterState.model_validate(changed.model_dump(mode="json"))

    assert set(revalidated.actor_economies) == {
        participant.id for participant in revalidated.participants
    }
    assert revalidated.active_participant_id == by_name[next_name]["id"]
    assert revalidated.round == expected_round


def test_remove_final_participant_returns_inactive_empty_state(service):
    started = service.start("s1", [goblin()])
    encounter = EncounterState.model_validate(started)

    changed = remove_participant(encounter, encounter.participants[0].id)
    revalidated = EncounterState.model_validate(changed.model_dump(mode="json"))

    assert revalidated.active is False
    assert revalidated.participants == []
    assert revalidated.active_participant_id is None
    assert revalidated.actor_economies == {}


def test_service_removal_persists_remaining_and_clears_final(service):
    started = service.start("s1", [player(), goblin()])
    player_id = next(
        participant["id"]
        for participant in started["participants"]
        if participant["character_link"]
    )
    goblin_id = next(
        participant["id"]
        for participant in started["participants"]
        if not participant["character_link"]
    )

    remaining = service.remove_participant("s1", goblin_id)
    assert remaining is not None
    assert [item["id"] for item in remaining["participants"]] == [player_id]
    assert set(remaining["actor_economies"]) == {player_id}
    assert service.get("s1") == remaining
    assert EncounterState.model_validate(remaining)

    assert service.remove_participant("s1", player_id) is None
    with pytest.raises(EncounterError) as error:
        service.get("s1")
    assert error.value.status_code == 404


def test_start_and_add_share_linked_and_default_npc_normalization(service):
    started = service.start(
        "s1",
        [
            player(hp_current=1, hp_max=50, conditions=[]),
            goblin(npc_profile=None),
        ],
    )
    assert started["participants"][0]["hp_current"] == 9
    assert started["participants"][0]["hp_max"] == 10
    assert started["participants"][0]["conditions"] == ["Inspired"]
    assert started["participants"][1]["npc_profile"] is not None
    assert all(CombatParticipant.model_validate(item) for item in started["participants"])

    service.end("s1")
    restarted = service.start("s1", [goblin(name="A")])
    added_linked = service.add_participant(
        "s1",
        player(
            name="Aria added",
            initiative=19,
            hp_current=1,
            hp_max=100,
            conditions=["Poisoned"],
        ),
    )
    added_npc = service.add_participant("s1", goblin(name="B", initiative=5, npc_profile=None))

    linked = next(item for item in added_npc["participants"] if item["character_link"])
    npc = next(item for item in added_npc["participants"] if item["name"] == "B")
    assert linked["hp_current"] == 9
    assert linked["hp_max"] == 10
    assert linked["conditions"] == ["Inspired"]
    assert linked["npc_profile"] is None
    assert npc["npc_profile"] is not None
    assert [item["id"] for item in added_linked["participants"]] == [
        item["id"] for item in added_npc["participants"] if item["name"] != "B"
    ]
    assert [item["order"] for item in added_npc["participants"]] == list(
        range(len(added_npc["participants"]))
    )
    assert len(restarted["participants"]) == 1


@pytest.mark.parametrize("failure", [KeyError("missing"), ValueError("invalid")])
def test_advance_maps_expected_commit_failures_to_conflict(service, monkeypatch, failure):
    service.start("s1", [player(), goblin()])

    def fail_commit(*args, **kwargs):
        raise failure

    monkeypatch.setattr(service.store, "commit_mutation", fail_commit)
    with pytest.raises(EncounterError) as error:
        service.advance("s1")

    assert error.value.status_code == 409


def test_advance_allows_unexpected_commit_failures_through(service, monkeypatch):
    service.start("s1", [player(), goblin()])
    failure = RuntimeError("unexpected")

    def fail_commit(*args, **kwargs):
        raise failure

    monkeypatch.setattr(service.store, "commit_mutation", fail_commit)
    with pytest.raises(RuntimeError) as error:
        service.advance("s1")

    assert error.value is failure


def test_advance_has_no_broad_exception_handler():
    source = textwrap.dedent(inspect.getsource(EncounterService.advance))
    tree = ast.parse(source)
    handlers = [node for node in ast.walk(tree) if isinstance(node, ast.ExceptHandler)]

    assert all(handler.type is not None for handler in handlers)
    assert all(
        "Exception"
        not in {node.id for node in ast.walk(handler.type) if isinstance(node, ast.Name)}
        for handler in handlers
        if handler.type is not None
    )
