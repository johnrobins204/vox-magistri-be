import inspect
from pathlib import Path

import pytest

from app.models.action_economy import (
    PersistentEconomyProfile,
    PersistentResource,
    PersistentResourceState,
)
from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy import action_economy_service
from app.services.action_economy.action_economy_service import ActionEconomyService


def test_action_economy_models_have_no_compatibility_bridges():
    repository = Path(__file__).parents[1]

    assert not (repository / "app/models/action_economy/legacy.py").exists()
    assert not hasattr(Character, "persistent_resources")
    assert not hasattr(PersistentEconomyProfile, "persistent_resources")
    assert not hasattr(PersistentEconomyProfile, "features")
    assert not hasattr(PersistentEconomyProfile, "inventory_charges")
    assert not hasattr(PersistentResource, "__getitem__")
    assert not hasattr(EncounterState, "transient_states")
    assert not hasattr(EncounterState, "transient_actor_state")


def test_action_economy_source_has_no_legacy_projectors_or_serializers():
    repository = Path(__file__).parents[1]
    package = repository / "app/models/action_economy"
    source = "\n".join(path.read_text() for path in package.glob("*.py"))

    for removed in (
        "_LegacySpellcastingProfile",
        "_LegacyPersistentResource",
        "project_legacy_economy_profile",
        "model_serializer",
        "decode_persistent_resource",
        "_accept_mode_names",
        "_accept_counts",
    ):
        assert removed not in source


def test_canonical_resource_types_and_fields_are_exact():
    profile_fields = set(PersistentEconomyProfile.model_fields)
    resource_fields = set(PersistentResource.model_fields)
    state_fields = set(PersistentResourceState.model_fields)

    assert profile_fields == {"combat_stats", "resources", "updated_at"}
    assert resource_fields == {
        "remaining",
        "maximum",
        "recharge_on",
        "updated_at",
    }
    assert state_fields == {"features", "inventory_charges", "updated_at"}


def test_actor_and_encounter_compatibility_validators_are_absent():
    assert "_accept_legacy_economy_profile" not in inspect.getsource(CombatParticipant)
    assert "_accept_actor_state_aliases" not in inspect.getsource(EncounterState)


def test_action_economy_service_has_no_compatibility_entry_points():
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[{"kind": "move", "distance_feet": 5}],
    )
    participant = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=10,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    encounter = EncounterState(
        participants=[participant],
        active_participant_id="hero",
    )
    character = Character.model_validate(
        {
            "identity": {
                "species_slug": "",
                "subspecies_slug": "",
                "background_slug": "",
                "alignment": None,
                "pronouns": "",
                "name": "Hero",
                "age": "",
                "height": "",
                "weight": "",
                "eyes": "",
                "skin": "",
                "hair": "",
                "appearance": "",
                "personality_traits": [],
                "ideals": [],
                "bonds": [],
                "flaws": [],
                "backstory": "",
            }
        }
    )
    service = ActionEconomyService()

    assert not hasattr(action_economy_service, "preview")
    assert "preview" not in action_economy_service.__all__

    with pytest.raises(TypeError):
        ActionEconomyService(session_store=object())
    with pytest.raises(TypeError):
        service.prepare_plan(
            plan,
            encounter,
            character_profile=character,
        )
    with pytest.raises(TypeError):
        service.preview(
            plan,
            encounter,
            character_profile=character,
        )
    with pytest.raises(TypeError):
        service.preview(plan, encounter, npc=participant.npc_profile)
