from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import Field

from app.constants import RULES
from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.inventory.base import InventoryItemBase


class EquipSlot(str, Enum):
    MAIN_HAND = "main_hand"
    OFF_HAND = "off_hand"
    TWO_HAND = "two_hand"
    ARMOR = "armor"
    SHIELD = "shield"
    HEAD = "head"
    NECK = "neck"
    CLOAK = "cloak"
    HANDS = "hands"
    RING_1 = "ring_1"
    RING_2 = "ring_2"
    WAIST = "waist"
    FEET = "feet"
    NONE = "none"


ArmorCategory = Literal["light", "medium", "heavy", "shield"]


class WeaponItem(InventoryItemBase):
    """Mutable weapon instance referencing canonical weapon stats by slug."""

    weapon_slug: str = ""
    equipped_slot: EquipSlot = EquipSlot.NONE
    damage_dice: str = "1d4"
    damage_type: str = "bludgeoning"
    versatile_dice: str = ""
    weapon_properties: list[str] = Field(default_factory=list)
    range_normal: int = Field(default=5, ge=0)
    range_long: int = Field(default=5, ge=0)
    attack_bonus: int = 0
    damage_bonus: int = 0

    @property
    def is_finesse(self) -> bool:
        return "finesse" in {p.lower() for p in self.weapon_properties}

    @property
    def is_ranged(self) -> bool:
        return "ammunition" in {p.lower() for p in self.weapon_properties} or self.range_normal > RULES.ranged_weapon_threshold_ft


class ArmorItem(InventoryItemBase):
    """Mutable armor or shield instance."""

    armor_slug: str = ""
    armor_category: ArmorCategory = "light"
    equipped: bool = False
    base_ac: int = Field(default=11, ge=0)
    ac_bonus: int = 0
    min_strength: int = Field(default=0, ge=0)
    stealth_disadvantage: bool = False

    def compute_ac(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus


class WondrousItem(InventoryItemBase):
    """Equippable wondrous gear, rings, staffs, or charged magic items."""

    equipped_slot: EquipSlot = EquipSlot.NONE
    max_charges: int | None = Field(default=None, ge=0)
    charges_remaining: int | None = Field(default=None, ge=0)
    recharge_formula: str = ""
    ac_bonus: int = 0

    def expend_charge(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def restore_charges(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before


class EquipmentLoadout(MutableDomainModel):
    """Manages equipped weapons, armor, shield, wondrous gear, and attunement."""

    weapons: list[WeaponItem] = Field(default_factory=list)
    armor: list[ArmorItem] = Field(default_factory=list)
    wondrous_items: list[WondrousItem] = Field(default_factory=list)
    max_attuned_items: int = Field(default=3, ge=1, le=6)

    @property
    def equipped_body_armor(self) -> ArmorItem | None:
        for item in self.armor:
            if item.equipped and item.armor_category != "shield":
                return item
        return None

    @property
    def equipped_shield(self) -> ArmorItem | None:
        for item in self.armor:
            if item.equipped and item.armor_category == "shield":
                return item
        return None

    @property
    def attuned_count(self) -> int:
        all_items: list[InventoryItemBase] = [
            *self.weapons,
            *self.armor,
            *self.wondrous_items,
        ]
        return sum(1 for item in all_items if item.attuned)

    def set_attuned(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def equip_armor(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if (
                target.armor_category == "shield"
                and other.armor_category == "shield"
                or target.armor_category != "shield"
                and other.armor_category != "shield"
            ):
                other.equipped = False
        target.equipped = True

    def compute_armor_class(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE and (
                not gear.requires_attunement or gear.attuned
            ):
                total += gear.ac_bonus
        return total

    @property
    def total_weight_lb(self) -> float:
        items: list[InventoryItemBase] = [*self.weapons, *self.armor, *self.wondrous_items]
        return round(sum(i.total_weight_lb for i in items), 2)

    def _find_item(self, item_id: str) -> InventoryItemBase:
        for collection in (self.weapons, self.armor, self.wondrous_items):
            for item in collection:
                if item.id == item_id:
                    return item
        raise DomainInvariantError(f"Equipment item not found: {item_id}")
