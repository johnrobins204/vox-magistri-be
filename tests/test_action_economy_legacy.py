from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState


def test_old_character_and_encounter_documents_get_safe_defaults():
    character = Character.model_validate({"name": "Aria", "hp_max": 10})
    dumped = character.model_dump(mode="json")
    assert dumped["ruleset"] == "5.5e"

    participant = CombatParticipant(
        name="Goblin",
        side="hostile",
        initiative=12,
        hp_current=7,
        hp_max=7,
    )
    encounter = EncounterState.model_validate(
        {
            "active": True,
            "round": 1,
            "active_participant_id": participant.id,
            "participants": [participant.model_dump(mode="json")],
        }
    )
    assert encounter.ruleset == "5.5e"
    assert encounter.round == 1


def test_character_and_encounter_reads_are_independent_copies():
    character = Character.model_validate({"name": "Aria", "hp_max": 10})
    first = character.model_dump(mode="json")
    first["name"] = "Changed"
    assert character.name == "Aria"

    participant = CombatParticipant(
        name="Goblin",
        side="hostile",
        initiative=12,
        hp_current=7,
        hp_max=7,
    )
    encounter = EncounterState(participants=[participant])
    copied = encounter.model_copy(deep=True)
    copied.participants[0].name = "Changed"
    assert encounter.participants[0].name == "Goblin"
