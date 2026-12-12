from copy import deepcopy

import pytest
from pydantic import ValidationError

from app.models.action_economy import (
    PersistentEconomyProfile,
    PersistentResource,
    PersistentResourceState,
)
from app.models.base import DomainInvariantError
from app.models.character.character import Character, HitPoints
from app.models.character.spellcasting import KnownSpell, SpellcastingProfile, SpellSlotPool
from app.services.action_economy.action_economy_resolutions import (
    resolve_spell,
)
from app.services.action_economy.action_economy_service import ActionEconomyError


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.values.pop(0)


@pytest.mark.parametrize(
    "value",
    [
        {"features": {"rage": {"remaining": -1, "maximum": 1}}},
        {"features": {"rage": {"remaining": 2, "maximum": 1}}},
        {"features": {"rage": {"remaining": 1, "maximum": 1, "recharge_on": "hour"}}},
        {"inventory_charges": {"wand": {"remaining": 2, "maximum": 1}}},
    ],
)
def test_persistent_resource_state_rejects_invalid_counts_and_recharge(value):
    with pytest.raises(ValidationError):
        PersistentResourceState.model_validate(value)


def test_persistent_resources_have_typed_copy_first_spend_and_recharge():
    state = PersistentResourceState(
        features={
            "second-wind": {
                "remaining": 1,
                "maximum": 1,
                "recharge_on": "short_rest",
            }
        },
        inventory_charges={"wand": {"remaining": 2, "maximum": 2, "recharge_on": "dawn"}},
    )

    spent = state.spend("second-wind", 1)
    recharged = spent.recharge("long_rest")

    assert state.features["second-wind"].remaining == 1
    assert spent.features["second-wind"].remaining == 0
    assert recharged.features["second-wind"].remaining == 1
    assert recharged.inventory_charges["wand"].remaining == 2


def character(*, name: str, **kwargs) -> Character:
    return Character(
        identity={"name": name},
        hit_points=HitPoints(current=10, maximum=10),
        **kwargs,
    )


def test_spell_known_prepared_spends_one_slot_or_no_slot_cantrip():
    mage = character(
        name="Mage",
        spellcasting=SpellcastingProfile(
            spells=[
                KnownSpell(spell_slug="magic-missile", prepared=True),
                KnownSpell(spell_slug="fire-bolt"),
            ],
            slots={
                1: SpellSlotPool(slot_level=1, max_slots=1),
                2: SpellSlotPool(slot_level=2),
            },
        ),
    )

    before = mage.model_dump(mode="json")
    spell = resolve_spell("magic-missile", mage, None, level=1)
    assert spell["success"] is True
    assert spell["slot_level"] == 1
    cantrip = resolve_spell("fire-bolt", mage, None, level=0)
    assert cantrip["success"] is True
    assert cantrip["slot_level"] == 0
    assert mage.model_dump(mode="json") == before

    mage.spellcasting.slots[1].used_slots = 1
    before_rejected = deepcopy(mage.model_dump(mode="json"))
    with pytest.raises(ActionEconomyError):
        resolve_spell("magic-missile", mage, None, level=1)
    assert mage.model_dump(mode="json") == before_rejected


def test_invalid_spell_rejects_without_rng_or_spend():
    rng = ScriptedRng([10])
    mage = character(
        name="Mage",
        spellcasting=SpellcastingProfile(slots={1: SpellSlotPool(slot_level=1, max_slots=2)}),
    )
    before = mage.model_dump(mode="json")
    with pytest.raises(ActionEconomyError):
        resolve_spell("not-known", mage, None, level=1, rng=rng)
    assert rng.calls == []
    assert mage.model_dump(mode="json") == before


def test_registered_feature_item_or_participant_charge_spends_once():
    state = PersistentResourceState(
        inventory_charges={"potion": PersistentResource(remaining=1, maximum=1)},
        features={"second-wind": PersistentResource(remaining=1, maximum=1)},
    )

    spent = state.spend("potion")

    assert spent.inventory_charges["potion"].remaining == 0
    assert state.inventory_charges["potion"].remaining == 1
    with pytest.raises(DomainInvariantError, match="persistent resource exhausted"):
        spent.spend("potion")


def test_unregistered_resource_rejects_atomically():
    state = PersistentResourceState()
    with pytest.raises(DomainInvariantError, match="unregistered persistent resource"):
        state.spend("missing")
    assert state.model_dump(exclude={"updated_at"}) == {"features": {}, "inventory_charges": {}}


def test_recharge_matching_resources_never_exceeds_maximum():
    state = PersistentResourceState(
        inventory_charges={"lantern": PersistentResource(remaining=0, maximum=0)},
        features={
            "second-wind": PersistentResource(remaining=0, maximum=1, recharge_on="short_rest"),
            "dawn": PersistentResource(remaining=1, maximum=2, recharge_on="dawn"),
        },
    )

    recharged = state.recharge("dawn")

    assert state.features["dawn"].remaining == 1
    assert recharged.features["dawn"].remaining == 2
    assert recharged.features["second-wind"].remaining == 0


def test_canonical_spell_and_resource_mutations_are_typed_and_copy_first():
    mage = character(
        name="Mage",
        spellcasting=SpellcastingProfile(
            spells=[KnownSpell(spell_slug="magic-missile", prepared=True)],
            slots={1: SpellSlotPool(slot_level=1, max_slots=1)},
        ),
        economy_profile=PersistentEconomyProfile(
            resources=PersistentResourceState(
                inventory_charges={
                    "wand": PersistentResource(remaining=1, maximum=1),
                }
            )
        ),
    )
    before = mage.model_dump(mode="json")

    spell = resolve_spell("magic-missile", mage, None)
    spent = spell["character"].economy_profile.resources.spend("wand")

    assert spell["character"].spellcasting.slots[1].remaining == 0
    assert spent.remaining("wand") == 0
    assert mage.model_dump(mode="json") == before


@pytest.mark.parametrize(
    ("raw", "remaining", "maximum"),
    [
        (3, 3, 3),
        ({"current": 2, "maximum": 4}, 2, 4),
        ({"uses_remaining": 1, "max_uses": 2}, 1, 2),
        ({"remaining": 1, "max": 3}, 1, 3),
        ({"current": 2, "max": 2, "recharge_on": "dawn"}, 2, 2),
    ],
)
def test_economy_profile_rejects_legacy_resource_inputs(raw, remaining, maximum):
    with pytest.raises(ValidationError):
        PersistentEconomyProfile.model_validate({"resources": {"inventory_charges": {"wand": raw}}})


def test_persistent_resource_has_only_canonical_fields_and_equality():
    resource = PersistentResource(
        remaining=1,
        maximum=2,
        recharge_on="short_rest",
    )

    assert resource.model_dump(exclude={"updated_at"}) == PersistentResource(
        remaining=1, maximum=2, recharge_on="short_rest"
    ).model_dump(exclude={"updated_at"})
    assert resource != 1
    with pytest.raises(TypeError):
        resource["current"]


@pytest.mark.parametrize(
    "raw",
    [
        1,
        {"current": 1, "maximum": 1},
        {"uses_remaining": 1, "max_uses": 1},
        {"remaining": 1, "max": 1},
    ],
)
def test_persistent_resource_constructor_rejects_legacy_inputs(raw):
    with pytest.raises(ValidationError):
        PersistentResource.model_validate(raw)


def test_persistent_resource_spend_is_copy_first_and_rejects_invalid_amounts():
    resource = PersistentResource(remaining=2, maximum=2)

    spent = resource.spend()

    assert resource.remaining == 2
    assert spent.remaining == 1
    assert spent is not resource
    with pytest.raises(DomainInvariantError, match="resource amount must be positive"):
        resource.spend(0)
    with pytest.raises(DomainInvariantError, match="persistent resource exhausted"):
        resource.spend(3)
    with pytest.raises(ValidationError, match="remaining resource count cannot exceed maximum"):
        PersistentResource(remaining=2, maximum=1)


@pytest.mark.parametrize(
    ("trigger", "expected"),
    [
        ("turn", 0),
        ("dawn", 3),
        ("short_rest", 0),
        ("long_rest", 0),
    ],
)
def test_persistent_resource_recharge_is_canonical(trigger, expected):
    state = PersistentResourceState(
        inventory_charges={
            "wand": {
                "remaining": 0,
                "maximum": 3,
                "recharge_on": "dawn",
            }
        }
    )

    recharged = state.recharge(trigger)

    assert recharged.inventory_charges["wand"].remaining == expected
    assert state.inventory_charges["wand"].remaining == 0
    with pytest.raises(ValueError, match="invalid recharge trigger"):
        state.recharge("sunrise")
