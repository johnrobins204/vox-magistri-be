from copy import deepcopy

import pytest

from app.models.action_economy import PersistentEconomyProfile
from app.models.character.character import Character
from app.services.action_economy_resolutions import (
    recharge_resources,
    resolve_resource,
    resolve_spell,
)
from app.services.action_economy_service import ActionEconomyError


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.values.pop(0)


def test_spell_known_prepared_spends_one_slot_or_no_slot_cantrip():
    character = Character(
        name="Mage",
        spellcasting={
            "prepared_spells": ["magic-missile"],
            "known_spells": ["fire-bolt"],
            "slots_current": {"level_1": 1, "level_2": 0},
        },
    )

    before = character.model_dump(mode="json")
    spell = resolve_spell("magic-missile", character, None, level=1)
    assert spell["success"] is True
    assert spell["slot_level"] == 1
    cantrip = resolve_spell("fire-bolt", character, None, level=0)
    assert cantrip["success"] is True
    assert cantrip["slot_level"] == 0
    assert character.model_dump(mode="json") == before

    character.spellcasting["slots_current"]["level_1"] = 0
    before_rejected = deepcopy(character.model_dump(mode="json"))
    with pytest.raises(ActionEconomyError):
        resolve_spell("magic-missile", character, None, level=1)
    assert character.model_dump(mode="json") == before_rejected


def test_invalid_spell_rejects_without_rng_or_spend():
    rng = ScriptedRng([10])
    character = Character(
        name="Mage", spellcasting={"prepared_spells": [], "slots_current": {"level_1": 2}}
    )
    before = character.model_dump(mode="json")
    with pytest.raises(ActionEconomyError):
        resolve_spell("not-known", character, None, level=1, rng=rng)
    assert rng.calls == []
    assert character.model_dump(mode="json") == before


def test_registered_feature_item_or_participant_charge_spends_once():
    character = Character(
        name="Hero",
        economy_profile=PersistentEconomyProfile(
            inventory_charges={"potion": 1},
            features={"second-wind": {"current": 1, "maximum": 1}},
        ),
    )
    first = resolve_resource("potion", character, None)
    assert first["remaining"] == 0
    assert character.economy_profile.inventory_charges["potion"] == 1
    with pytest.raises(ActionEconomyError):
        resolve_resource("potion", first["character"], None)


def test_unregistered_resource_rejects_atomically():
    character = Character(name="Hero")
    before = character.model_dump(mode="json")
    with pytest.raises(ActionEconomyError):
        resolve_resource("missing", character, None)
    assert character.model_dump(mode="json") == before


def test_recharge_matching_resources_never_exceeds_maximum():
    character = Character(
        name="Hero",
        economy_profile=PersistentEconomyProfile(
            inventory_charges={"lantern": 1},
        ),
    )
    character.economy_profile.inventory_charges = {"lantern": 0}
    character.progression = {
        "features": [
            {
                "slug": "second-wind",
                "name": "Second Wind",
                "max_uses": 1,
                "uses_remaining": 0,
                "recharge_on": "short_rest",
            },
            {
                "slug": "dawn",
                "name": "Dawn",
                "max_uses": 2,
                "uses_remaining": 1,
                "recharge_on": "dawn",
            },
        ]
    }
    before = character.model_dump(mode="json")
    result = recharge_resources(character, None, "dawn")
    assert character.model_dump(mode="json") == before
    assert result["character"] is not character
