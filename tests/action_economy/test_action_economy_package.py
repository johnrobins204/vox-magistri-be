import inspect
import json
import subprocess
import sys
from dataclasses import is_dataclass
from pathlib import Path
from typing import get_args

import pytest
from pydantic import BaseModel

import app.models.action_economy as action_economy
from app.models.character.character import Character
from app.models.encounter import EncounterState

EXPECTED_PUBLIC_NAMES = [
    "EconomyCombatStats",
    "FiniteActionEconomy",
    "MovementState",
    "NPCProfile",
    "ParticipantEconomyState",
    "PersistentEconomyProfile",
    "PersistentResource",
    "PersistentResourceState",
    "PlanProgress",
    "ResolvedActor",
    "Ruleset",
]

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "app" / "models" / "action_economy"


def _without_updated_at(value):
    if isinstance(value, dict):
        return {
            key: _without_updated_at(item) for key, item in value.items() if key != "updated_at"
        }
    if isinstance(value, list):
        return [_without_updated_at(item) for item in value]
    return value


def test_root_public_exports_are_exact_and_match_wildcard_imports():
    assert action_economy.__all__ == EXPECTED_PUBLIC_NAMES

    namespace = {}
    exec("from app.models.action_economy import *", namespace)

    assert [name for name in namespace if name != "__builtins__"] == EXPECTED_PUBLIC_NAMES
    for name in EXPECTED_PUBLIC_NAMES:
        assert namespace[name] is getattr(action_economy, name)


def test_root_public_exports_keep_their_public_object_kinds():
    model_names = set(EXPECTED_PUBLIC_NAMES) - {
        "ResolvedActor",
        "Ruleset",
    }
    assert all(inspect.isclass(getattr(action_economy, name)) for name in model_names)
    assert all(issubclass(getattr(action_economy, name), BaseModel) for name in model_names)
    assert is_dataclass(action_economy.ResolvedActor)
    assert action_economy.ResolvedActor.__dataclass_params__.frozen is True
    assert get_args(action_economy.Ruleset) == ("5.5e",)


def test_required_package_modules_reexport_the_exact_root_objects():
    from app.models.action_economy import actors, resources, state

    expected_modules = {
        "state": {
            "Ruleset",
            "MovementState",
            "FiniteActionEconomy",
            "PlanProgress",
            "ParticipantEconomyState",
        },
        "resources": {"PersistentResource", "PersistentResourceState"},
        "actors": {
            "EconomyCombatStats",
            "PersistentEconomyProfile",
            "NPCProfile",
            "ResolvedActor",
        },
    }
    for module_name, module in (
        ("state", state),
        ("resources", resources),
        ("actors", actors),
    ):
        for name in expected_modules[module_name]:
            assert getattr(module, name) is getattr(action_economy, name)


@pytest.mark.parametrize(
    "imports",
    [
        (
            "from app.models.character.character import Character",
            "from app.models.action_economy import NPCProfile, ResolvedActor",
        ),
        (
            "from app.models.action_economy import NPCProfile, ResolvedActor",
            "from app.models.character.character import Character",
        ),
        (
            "from app.models.character import Character",
            "from app.models.encounter import EncounterState",
            "from app.models.action_economy.actors import ResolvedActor",
        ),
        (
            "from app.models.encounter import EncounterState",
            "from app.models.character import Character",
            "from app.models.action_economy import PersistentEconomyProfile",
        ),
    ],
)
def test_character_and_action_economy_imports_succeed_in_adversarial_order(imports):
    result = subprocess.run(
        [sys.executable, "-c", "; ".join(imports)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr


def test_action_economy_layout_uses_the_approved_package_split():
    assert not (ROOT / "app" / "models" / "action_economy.py").exists()
    assert {path.name for path in PACKAGE.iterdir() if path.suffix == ".py"} == {
        "__init__.py",
        "state.py",
        "resources.py",
        "actors.py",
    }


def test_character_encounter_and_npc_documents_keep_their_exact_shapes():
    character = Character.model_validate(
        {
            "id": "hero-1",
            "identity": {
                "species_slug": "",
                "subspecies_slug": "",
                "background_slug": "",
                "alignment": None,
                "pronouns": "",
                "name": "Aria",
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
            },
            "hit_points": {
                "current": 8,
                "maximum": 10,
                "temporary": 0,
                "hit_dice_current": {},
                "hit_dice_max": {},
                "death_successes": 0,
                "death_failures": 0,
            },
            "abilities": {
                "strength": 10,
                "dexterity": 10,
                "constitution": 10,
                "intelligence": 10,
                "wisdom": 10,
                "charisma": 10,
            },
            "proficiencies": {
                "saving_throws": [],
                "half_skills": [],
                "skills": [],
                "expertise": [],
                "armor": [],
                "weapons": [],
                "tools": [],
                "languages": ["Common"],
            },
            "progression": {
                "classes": [],
                "xp": 0,
                "milestone_leveling": True,
                "feats": [],
            },
            "skills": {
                "misc_skill_bonuses": {},
                "misc_save_bonuses": {},
                "passive_bonuses": {},
            },
            "spellcasting": {
                "spellcasting_ability": None,
                "slots": {},
                "pact_slots": None,
                "spells": [],
                "dc_bonus": 0,
                "attack_bonus": 0,
            },
            "economy_profile": {
                "combat_stats": {
                    "speed_walk": 30,
                    "speed_fly": 0,
                    "speed_swim": 0,
                    "speed_climb": 0,
                    "speed_burrow": 0,
                    "armor_class": 10,
                    "initiative_bonus": 0,
                    "passive_perception": 10,
                    "passive_investigation": 10,
                    "passive_insight": 10,
                },
                "resources": {
                    "features": {},
                    "inventory_charges": {
                        "potion": {
                            "remaining": 1,
                            "maximum": 1,
                            "recharge_on": "none",
                        }
                    },
                },
            },
        }
    )
    character_shape = character.model_dump(mode="json")

    assert set(character_shape) == {
        "id",
        "identity",
        "proficiencies",
        "hit_points",
        "ac",
        "abilities",
        "conditions",
        "treasure",
        "notes",
        "inventory",
        "mounts_and_vehicles",
        "strongholds",
        "ruleset",
        "economy_profile",
        "spellcasting",
        "progression",
        "skills",
        "updated_at",
    }
    assert set(character_shape["economy_profile"]) == {
        "combat_stats",
        "resources",
        "updated_at",
    }
    assert _without_updated_at(character_shape["economy_profile"]) == {
        "combat_stats": {
            "speed_walk": 30,
            "speed_fly": 0,
            "speed_swim": 0,
            "speed_climb": 0,
            "speed_burrow": 0,
            "armor_class": 10,
            "initiative_bonus": 0,
            "passive_perception": 10,
            "passive_investigation": 10,
            "passive_insight": 10,
        },
        "resources": {
            "features": {},
            "inventory_charges": {
                "potion": {
                    "remaining": 1,
                    "maximum": 1,
                    "recharge_on": "none",
                }
            },
        },
    }

    participant = {
        "id": "wolf",
        "name": "Wolf",
        "side": "hostile",
        "initiative": 10,
        "hp_current": 7,
        "hp_max": 7,
        "npc_profile": {
            "abilities": {
                "strength": 10,
                "dexterity": 10,
                "constitution": 10,
                "intelligence": 10,
                "wisdom": 10,
                "charisma": 10,
            },
            "progression": {
                "classes": [],
                "xp": 0,
                "milestone_leveling": True,
                "feats": [],
            },
            "proficiencies": {
                "saving_throws": [],
                "half_skills": [],
                "skills": [],
                "expertise": [],
                "armor": [],
                "weapons": [],
                "tools": [],
                "languages": ["Common"],
            },
            "skills": {
                "misc_skill_bonuses": {},
                "misc_save_bonuses": {},
                "passive_bonuses": {},
            },
            "spellcasting": {
                "spellcasting_ability": None,
                "slots": {},
                "pact_slots": None,
                "spells": [],
                "dc_bonus": 0,
                "attack_bonus": 0,
            },
            "combat_stats": {
                "speed_walk": 30,
                "speed_fly": 0,
                "speed_swim": 0,
                "speed_climb": 0,
                "speed_burrow": 0,
                "armor_class": 10,
                "initiative_bonus": 0,
                "passive_perception": 10,
                "passive_investigation": 10,
                "passive_insight": 10,
            },
            "resources": {
                "features": {
                    "bite": {
                        "remaining": 1,
                        "maximum": 1,
                        "recharge_on": "none",
                    }
                },
                "inventory_charges": {},
            },
        },
    }
    encounter = EncounterState.model_validate(
        {
            "id": "encounter-1",
            "round": 2,
            "participants": [participant],
        }
    )
    encounter_shape = encounter.model_dump(mode="json")

    assert set(encounter_shape) == {
        "id",
        "active",
        "round",
        "active_participant_id",
        "participants",
        "ruleset",
        "actor_economies",
    }
    assert set(encounter_shape["participants"][0]) == {
        "id",
        "name",
        "side",
        "initiative",
        "hp_current",
        "hp_max",
        "conditions",
        "character_link",
        "order",
        "npc_profile",
    }
    assert set(encounter_shape["participants"][0]["npc_profile"]) == {
        "abilities",
        "progression",
        "proficiencies",
        "skills",
        "spellcasting",
        "combat_stats",
        "resources",
        "updated_at",
    }
    assert encounter_shape["actor_economies"]["wolf"]["participant_id"] == "wolf"
    assert (
        encounter_shape["participants"][0]["npc_profile"]["resources"]["features"]["bite"][
            "remaining"
        ]
        == 1
    )


def test_representative_json_documents_round_trip_at_json_value_equality():
    character = Character.model_validate(
        {
            "id": "hero-1",
            "identity": {
                "species_slug": "",
                "subspecies_slug": "",
                "background_slug": "",
                "alignment": None,
                "pronouns": "",
                "name": "Aria",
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
            },
            "abilities": {
                "strength": 10,
                "dexterity": 10,
                "constitution": 10,
                "intelligence": 10,
                "wisdom": 10,
                "charisma": 10,
            },
            "proficiencies": {
                "saving_throws": [],
                "half_skills": [],
                "skills": [],
                "expertise": [],
                "armor": [],
                "weapons": [],
                "tools": [],
                "languages": ["Common"],
            },
            "progression": {
                "classes": [],
                "xp": 0,
                "milestone_leveling": True,
                "feats": [],
            },
            "skills": {
                "misc_skill_bonuses": {},
                "misc_save_bonuses": {},
                "passive_bonuses": {},
            },
            "spellcasting": {
                "spellcasting_ability": None,
                "slots": {},
                "pact_slots": None,
                "spells": [],
                "dc_bonus": 0,
                "attack_bonus": 0,
            },
            "economy_profile": {
                "combat_stats": {
                    "speed_walk": 30,
                    "speed_fly": 0,
                    "speed_swim": 0,
                    "speed_climb": 0,
                    "speed_burrow": 0,
                    "armor_class": 10,
                    "initiative_bonus": 0,
                    "passive_perception": 10,
                    "passive_investigation": 10,
                    "passive_insight": 10,
                },
                "resources": {
                    "features": {
                        "second-wind": {
                            "remaining": 1,
                            "maximum": 1,
                            "recharge_on": "short_rest",
                        }
                    },
                    "inventory_charges": {},
                },
            },
        }
    )
    encounter = EncounterState.model_validate(
        {
            "id": "encounter-1",
            "participants": [
                {
                    "id": "wolf",
                    "name": "Wolf",
                    "side": "hostile",
                    "initiative": 10,
                    "hp_current": 7,
                    "hp_max": 7,
                    "npc_profile": {
                        "abilities": {
                            "strength": 10,
                            "dexterity": 10,
                            "constitution": 10,
                            "intelligence": 10,
                            "wisdom": 10,
                            "charisma": 10,
                        },
                        "progression": {
                            "classes": [],
                            "xp": 0,
                            "milestone_leveling": True,
                            "feats": [],
                        },
                        "proficiencies": {
                            "saving_throws": [],
                            "half_skills": [],
                            "skills": [],
                            "expertise": [],
                            "armor": [],
                            "weapons": [],
                            "tools": [],
                            "languages": ["Common"],
                        },
                        "skills": {
                            "misc_skill_bonuses": {},
                            "misc_save_bonuses": {},
                            "passive_bonuses": {},
                        },
                        "spellcasting": {
                            "spellcasting_ability": None,
                            "slots": {},
                            "pact_slots": None,
                            "spells": [],
                            "dc_bonus": 0,
                            "attack_bonus": 0,
                        },
                        "combat_stats": {
                            "speed_walk": 30,
                            "speed_fly": 0,
                            "speed_swim": 0,
                            "speed_climb": 0,
                            "speed_burrow": 0,
                            "armor_class": 10,
                            "initiative_bonus": 0,
                            "passive_perception": 10,
                            "passive_investigation": 10,
                            "passive_insight": 10,
                        },
                        "resources": {
                            "features": {},
                            "inventory_charges": {
                                "charge": {
                                    "remaining": 2,
                                    "maximum": 2,
                                    "recharge_on": "none",
                                }
                            },
                        },
                    },
                }
            ],
        }
    )

    for model, model_type in ((character, Character), (encounter, EncounterState)):
        dumped = json.loads(json.dumps(model.model_dump(mode="json")))
        assert model_type.model_validate(dumped).model_dump(mode="json") == dumped

    portable = character.to_portable_document(
        revision=3,
        created_at="2026-01-01T00:00:00+00:00",
        modified_at="2026-01-02T00:00:00+00:00",
    )
    wire = json.loads(json.dumps(portable))
    restored = Character.from_portable_document(wire)
    assert _without_updated_at(restored.model_dump(mode="json")) == _without_updated_at(
        character.model_dump(mode="json")
    )
