from app.intelligence.prompt_builders import build_encounter_section


def test_builds_bounded_active_encounter_section():
    encounter = {
        "active": True,
        "round": 3,
        "active_participant_id": "p1",
        "participants": [
            {
                "id": "p1",
                "name": "Aria",
                "side": "player",
                "initiative": 18,
                "hp_current": 4,
                "hp_max": 10,
                "conditions": ["Prone"],
            },
            {
                "id": "p2",
                "name": "Goblin",
                "side": "hostile",
                "initiative": 12,
                "hp_current": 7,
                "hp_max": 7,
                "conditions": [],
            },
        ],
    }

    section = build_encounter_section(encounter)

    assert "Round: 3" in section
    assert "Active turn: Aria" in section
    assert "Aria (player): HP 4/10" in section
    assert "conditions: Prone" in section
    assert "Goblin (hostile): HP 7/7" in section
    assert "conditions: none" in section
    assert len(section) <= 1500


def test_inactive_missing_or_too_small_encounter_is_noop():
    assert build_encounter_section(None) == ""
    assert build_encounter_section({"active": False, "participants": []}) == ""
    assert (
        build_encounter_section(
            {
                "active": True,
                "round": 1,
                "active_participant_id": "p1",
                "participants": [{"id": "p1", "name": "Aria"}],
            },
            budget_chars=1,
        )
        == ""
    )
