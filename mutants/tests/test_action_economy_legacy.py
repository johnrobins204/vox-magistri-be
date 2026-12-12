import pytest
from pydantic import ValidationError

from app.models.action_economy import PersistentEconomyProfile
from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState


def test_canonical_character_and_encounter_documents_use_canonical_defaults():
    character = Character.model_validate({"identity": {"name": "Aria"}})
    encounter = EncounterState.model_validate(
        {
            "participants": [
                {
                    "name": "Goblin",
                    "side": "hostile",
                    "initiative": 12,
                    "hp_current": 7,
                    "hp_max": 7,
                }
            ]
        }
    )

    assert character.ruleset == "5.5e"
    assert encounter.ruleset == "5.5e"
    assert encounter.round == 1


@pytest.mark.parametrize(
    "raw",
    [
        {"spellcasting": {"slots_current": {"level_1": 1}}},
        {"spellcasting": {"known_spells": ["fire-bolt"]}},
        {"spellcasting": {"prepared_spells": ["fire-bolt"]}},
        {"proficiencies": {"skills": {"perception": "expertise"}}},
        {"checks_and_saves": {"wisdom": {"misc_bonus": 1}}},
        {"features": {"second-wind": 1}},
        {"inventory_charges": {"potion": 1}},
    ],
)
def test_removed_persistent_economy_profile_shapes_are_rejected(raw):
    with pytest.raises(ValidationError):
        PersistentEconomyProfile.model_validate(raw)


@pytest.mark.parametrize(
    "resources",
    [
        {"inventory_charges": {"potion": 1}},
        {"inventory_charges": {"potion": {"current": 1, "maximum": 1}}},
        {"inventory_charges": {"potion": {"uses_remaining": 1, "max_uses": 1}}},
        {"features": {"rage": {"remaining": 1, "max": 1}}},
    ],
)
def test_removed_resource_shapes_are_rejected(resources):
    with pytest.raises(ValidationError):
        PersistentEconomyProfile.model_validate({"resources": resources})


@pytest.mark.parametrize(
    "document",
    [
        {
            "economy_profile": {
                "spellcasting": {
                    "casting_ability": "intelligence",
                    "slots_current": {"level_1": 1},
                }
            }
        },
        {"economy_profile": {"inventory_charges": {"potion": 1}}},
        {"economy_profile": {"proficiencies": {"skills": {}}}},
    ],
)
def test_character_rejects_economy_compatibility_documents(document):
    with pytest.raises(ValidationError):
        Character.model_validate({"identity": {"name": "Aria"}, **document})


def test_participant_economy_profile_alias_is_rejected():
    with pytest.raises(ValidationError):
        CombatParticipant.model_validate(
            {
                "name": "Guard",
                "side": "hostile",
                "initiative": 10,
                "hp_current": 10,
                "hp_max": 10,
                "economy_profile": {"resources": {}},
            }
        )


def test_encounter_transient_aliases_are_rejected():
    participant = {
        "id": "npc",
        "name": "Guard",
        "side": "hostile",
        "initiative": 10,
        "hp_current": 10,
        "hp_max": 10,
    }
    for alias in ("participant_economy", "participant_states", "transient_states"):
        with pytest.raises(ValidationError):
            EncounterState.model_validate(
                {
                    "participants": [participant],
                    alias: {"npc": {"participant_id": "npc"}},
                }
            )


def test_canonical_character_session_and_portable_documents_round_trip():
    character = Character.model_validate(
        {
            "id": "hero",
            "identity": {"name": "Aria"},
            "spellcasting": {
                "spellcasting_ability": "wisdom",
                "slots": {
                    "1": {
                        "slot_level": 1,
                        "max_slots": 2,
                        "used_slots": 1,
                    }
                },
                "spells": [{"spell_slug": "cure-wounds", "prepared": True}],
            },
            "economy_profile": {
                "resources": {
                    "features": {
                        "second-wind": {
                            "remaining": 1,
                            "maximum": 1,
                            "recharge_on": "short_rest",
                        }
                    },
                    "inventory_charges": {
                        "wand": {
                            "remaining": 2,
                            "maximum": 3,
                            "recharge_on": "dawn",
                        }
                    },
                }
            },
        }
    )

    session = character.to_session_payload()
    assert Character.from_session_payload(session).model_dump(mode="json") == session
    portable = character.to_portable_document()
    restored = Character.from_portable_document(portable).model_dump(mode="json")
    assert restored["identity"] == session["identity"]
    assert restored["spellcasting"] == session["spellcasting"]
    assert restored["economy_profile"]["combat_stats"] == session["economy_profile"]["combat_stats"]
    assert (
        restored["economy_profile"]["resources"]["features"]
        == session["economy_profile"]["resources"]["features"]
    )


@pytest.mark.parametrize(
    "mutate",
    [
        lambda payload: payload.update({"hitpoints": payload.pop("hitPoints")}),
        lambda payload: payload.update({"hp_current": 10}),
        lambda payload: payload["abilities"].update({"STR": payload["abilities"].pop("strength")}),
        lambda payload: payload["economyProfile"].update({"inventory_charges": {"wand": 1}}),
    ],
)
def test_portable_document_rejects_removed_character_aliases(mutate):
    character = Character.model_validate({"identity": {"name": "Aria"}})
    document = character.to_portable_document()
    mutate(document["character"])
    with pytest.raises((ValidationError, ValueError)):
        Character.from_portable_document(document)
