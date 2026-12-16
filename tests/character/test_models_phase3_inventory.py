from __future__ import annotations

import pytest

from app.models.base import DomainInvariantError
from app.models.character import AbilityScores, Character
from app.models.inventory import (
    ArmorItem,
    ConsumableItem,
    ContainerItem,
    WondrousItem,
)


def test_equipped_armor_and_shield_ac_calculation() -> None:
    char = Character(identity={"name": "Garrick"}, abilities=AbilityScores(dexterity=16))
    dex_mod = char.abilities.modifier("dexterity")
    # Unarmored: 10 + 3 DEX = 13
    assert char.inventory.equipment.compute_armor_class(dex_mod) == 13

    breastplate = ArmorItem(
        name="Breastplate",
        armor_category="medium",
        base_ac=14,
        unit_weight_lb=20.0,
    )
    shield = ArmorItem(
        name="Shield",
        armor_category="shield",
        base_ac=2,
        unit_weight_lb=6.0,
    )
    char.inventory.equipment.armor.extend([breastplate, shield])
    char.inventory.equipment.equip_armor(breastplate.id)
    char.inventory.equipment.equip_armor(shield.id)

    # Medium armor caps DEX at +2: 14 + 2 + 2 (shield) = 18
    assert char.inventory.equipment.compute_armor_class(dex_mod) == 18


def test_attunement_limit_enforced() -> None:
    char = Character(identity={"name": "Mira"})
    items = [WondrousItem(name=f"Relic {idx}", requires_attunement=True) for idx in range(4)]
    char.inventory.equipment.wondrous_items.extend(items)
    for idx in range(3):
        char.inventory.equipment.set_attuned(items[idx].id, True)

    with pytest.raises(DomainInvariantError):
        char.inventory.equipment.set_attuned(items[3].id, True)


def test_bag_of_holding_weight_reduction_and_consumables() -> None:
    char = Character(identity={"name": "Pip"}, abilities=AbilityScores(strength=10))
    bag = ContainerItem(
        name="Bag of Holding",
        tare_weight_lb=15.0,
        capacity_lb=500.0,
        weight_reduction_factor=0.0,
    )
    rations = ConsumableItem(
        name="Rations (1 day)",
        consumable_category="ration",
        quantity=20,
        unit_weight_lb=2.0,
    )
    char.inventory.containers.append(bag)
    char.inventory.consumables.append(rations)
    char.inventory.move_item_to_container(rations.id, bag.id)

    # 40 lb of rations inside Bag of Holding adds 0 lb external weight; only 15 lb bag counts
    assert char.inventory.total_carried_weight_lb == 15.0
    assert char.inventory.encumbrance_status(char.abilities.strength) == "unencumbered"

    rations.consume(3)
    assert rations.quantity == 17
