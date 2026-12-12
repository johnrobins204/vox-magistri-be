from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.inventory.base import InventoryItemBase
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
        return "ammunition" in {p.lower() for p in self.weapon_properties} or self.range_normal > 15
mutants_xǁArmorItemǁcompute_ac__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class ArmorItem(InventoryItemBase):
    """Mutable armor or shield instance."""

    armor_slug: str = ""
    armor_category: ArmorCategory = "light"
    equipped: bool = False
    base_ac: int = Field(default=11, ge=0)
    ac_bonus: int = 0
    min_strength: int = Field(default=0, ge=0)
    stealth_disadvantage: bool = False

    @_mutmut_mutated(mutants_xǁArmorItemǁcompute_ac__mutmut)
    def compute_ac(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_orig(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_1(self, dex_mod: int) -> int:
        if self.armor_category != "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_2(self, dex_mod: int) -> int:
        if self.armor_category == "XXshieldXX":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_3(self, dex_mod: int) -> int:
        if self.armor_category == "SHIELD":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_4(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac - self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_5(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category != "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_6(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "XXlightXX":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_7(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "LIGHT":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_8(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod - self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_9(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac - dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_10(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category != "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_11(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "XXmediumXX":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_12(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "MEDIUM":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_13(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) - self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_14(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac - min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_15(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(None, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_16(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, None) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_17(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_18(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, ) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_19(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(3, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac + self.ac_bonus

    def xǁArmorItemǁcompute_ac__mutmut_20(self, dex_mod: int) -> int:
        if self.armor_category == "shield":
            return self.base_ac + self.ac_bonus
        if self.armor_category == "light":
            return self.base_ac + dex_mod + self.ac_bonus
        if self.armor_category == "medium":
            return self.base_ac + min(2, dex_mod) + self.ac_bonus
        # heavy armor adds no DEX modifier
        return self.base_ac - self.ac_bonus

mutants_xǁArmorItemǁcompute_ac__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_1'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_1') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_2'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_2') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_3'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_3') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_4'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_4') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_5'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_5') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_6'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_6') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_7'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_7') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_8'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_8') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_9'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_9') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_10'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_10') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_11'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_11') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_12'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_12') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_13'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_13') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_14'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_14') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_15'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_15') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_16'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_16') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_17'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_17') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_18'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_18') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_19'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_19') # type: ignore # mutmut generated
mutants_xǁArmorItemǁcompute_ac__mutmut['xǁArmorItemǁcompute_ac__mutmut_20'] = _mutmut_get_class_attribute(ArmorItem, 'xǁArmorItemǁcompute_ac__mutmut_20') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class WondrousItem(InventoryItemBase):
    """Equippable wondrous gear, rings, staffs, or charged magic items."""

    equipped_slot: EquipSlot = EquipSlot.NONE
    max_charges: int | None = Field(default=None, ge=0)
    charges_remaining: int | None = Field(default=None, ge=0)
    recharge_formula: str = ""
    ac_bonus: int = 0

    @_mutmut_mutated(mutants_xǁWondrousItemǁexpend_charge__mutmut)
    def expend_charge(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_orig(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_1(self, count: int = 2) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_2(self, count: int = 1) -> None:
        if self.max_charges is None and self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_3(self, count: int = 1) -> None:
        if self.max_charges is not None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_4(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is not None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_5(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count <= 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_6(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 2:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_7(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError(None)
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_8(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("XXMust expend at least 1 chargeXX")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_9(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_10(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("MUST EXPEND AT LEAST 1 CHARGE")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_11(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining <= count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_12(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(None)
        self.charges_remaining -= count

    def xǁWondrousItemǁexpend_charge__mutmut_13(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining = count

    def xǁWondrousItemǁexpend_charge__mutmut_14(self, count: int = 1) -> None:
        if self.max_charges is None or self.charges_remaining is None:
            return
        if count < 1:
            raise DomainInvariantError("Must expend at least 1 charge")
        if self.charges_remaining < count:
            raise DomainInvariantError(f"Insufficient charges on {self.name}")
        self.charges_remaining += count

    @_mutmut_mutated(mutants_xǁWondrousItemǁrestore_charges__mutmut)
    def restore_charges(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_orig(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_1(self, count: int) -> int:
        if self.max_charges is None and self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_2(self, count: int) -> int:
        if self.max_charges is not None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_3(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is not None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_4(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 1
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_5(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count <= 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_6(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 1:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_7(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError(None)
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_8(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("XXCannot restore negative chargesXX")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_9(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_10(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("CANNOT RESTORE NEGATIVE CHARGES")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_11(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = None
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_12(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = None
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_13(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(None, self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_14(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, None)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_15(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.charges_remaining + count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_16(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, )
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_17(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining - count)
        return self.charges_remaining - before

    def xǁWondrousItemǁrestore_charges__mutmut_18(self, count: int) -> int:
        if self.max_charges is None or self.charges_remaining is None:
            return 0
        if count < 0:
            raise DomainInvariantError("Cannot restore negative charges")
        before = self.charges_remaining
        self.charges_remaining = min(self.max_charges, self.charges_remaining + count)
        return self.charges_remaining + before

mutants_xǁWondrousItemǁexpend_charge__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_1'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_1') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_2'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_2') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_3'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_3') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_4'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_4') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_5'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_5') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_6'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_6') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_7'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_7') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_8'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_8') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_9'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_9') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_10'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_10') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_11'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_11') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_12'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_12') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_13'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_13') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁexpend_charge__mutmut['xǁWondrousItemǁexpend_charge__mutmut_14'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁexpend_charge__mutmut_14') # type: ignore # mutmut generated

mutants_xǁWondrousItemǁrestore_charges__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_1'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_1') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_2'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_2') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_3'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_3') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_4'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_4') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_5'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_5') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_6'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_6') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_7'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_7') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_8'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_8') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_9'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_9') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_10'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_10') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_11'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_11') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_12'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_12') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_13'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_13') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_14'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_14') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_15'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_15') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_16'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_16') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_17'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_17') # type: ignore # mutmut generated
mutants_xǁWondrousItemǁrestore_charges__mutmut['xǁWondrousItemǁrestore_charges__mutmut_18'] = _mutmut_get_class_attribute(WondrousItem, 'xǁWondrousItemǁrestore_charges__mutmut_18') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁ_find_item__mutmut: MutantDict = {}  # type: ignore # mutmut generated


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

    @_mutmut_mutated(mutants_xǁEquipmentLoadoutǁset_attuned__mutmut)
    def set_attuned(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_orig(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_1(self, item_id: str, attuned: bool) -> None:
        target = None
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_2(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(None)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_3(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned or not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_4(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_5(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(None)
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_6(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned or self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_7(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned or not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_8(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_9(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count > self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_10(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(None)
        target.attuned = attuned

    def xǁEquipmentLoadoutǁset_attuned__mutmut_11(self, item_id: str, attuned: bool) -> None:
        target = self._find_item(item_id)
        if attuned and not target.requires_attunement:
            raise DomainInvariantError(f"{target.name} does not require attunement")
        if attuned and not target.attuned and self.attuned_count >= self.max_attuned_items:
            raise DomainInvariantError(f"Attunement limit reached ({self.max_attuned_items} items)")
        target.attuned = None

    @_mutmut_mutated(mutants_xǁEquipmentLoadoutǁequip_armor__mutmut)
    def equip_armor(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_orig(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_1(self, item_id: str) -> None:
        target = None
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_2(self, item_id: str) -> None:
        target = next(None, None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_3(self, item_id: str) -> None:
        target = next(None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_4(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), )
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_5(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id != item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_6(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is not None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_7(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(None)
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_8(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" or other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_9(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category != "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_10(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "XXshieldXX" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_11(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "SHIELD" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_12(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category != "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_13(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "XXshieldXX":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_14(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "SHIELD":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_15(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = None
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_16(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = True
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_17(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" or other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_18(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category == "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_19(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "XXshieldXX" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_20(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "SHIELD" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_21(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category == "shield":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_22(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "XXshieldXX":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_23(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "SHIELD":
                other.equipped = False
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_24(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = None
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_25(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = True
        target.equipped = True

    def xǁEquipmentLoadoutǁequip_armor__mutmut_26(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = None

    def xǁEquipmentLoadoutǁequip_armor__mutmut_27(self, item_id: str) -> None:
        target = next((a for a in self.armor if a.id == item_id), None)
        if target is None:
            raise DomainInvariantError(f"Armor item not found: {item_id}")
        for other in self.armor:
            if target.armor_category == "shield" and other.armor_category == "shield":
                other.equipped = False
            elif target.armor_category != "shield" and other.armor_category != "shield":
                other.equipped = False
        target.equipped = False

    @_mutmut_mutated(mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut)
    def compute_armor_class(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_orig(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_1(self, dex_mod: int, *, base_unarmored_ac: int = 11) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_2(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = None
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_3(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = None
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_4(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if (body is not None) and False else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_5(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if (body is not None) or True else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_6(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(None) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_7(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_8(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac - dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_9(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = None
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_10(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_11(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total = shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_12(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total -= shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_13(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(None)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_14(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot == EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_15(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement and gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_16(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if gear.requires_attunement or gear.attuned:
                    total += gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_17(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total = gear.ac_bonus
        return total

    def xǁEquipmentLoadoutǁcompute_armor_class__mutmut_18(self, dex_mod: int, *, base_unarmored_ac: int = 10) -> int:
        body = self.equipped_body_armor
        total = body.compute_ac(dex_mod) if body is not None else (base_unarmored_ac + dex_mod)
        shield = self.equipped_shield
        if shield is not None:
            total += shield.compute_ac(dex_mod)
        for gear in self.wondrous_items:
            if gear.equipped_slot != EquipSlot.NONE:
                if not gear.requires_attunement or gear.attuned:
                    total -= gear.ac_bonus
        return total

    @property
    def total_weight_lb(self) -> float:
        items: list[InventoryItemBase] = [*self.weapons, *self.armor, *self.wondrous_items]
        return round(sum(i.total_weight_lb for i in items), 2)

    @_mutmut_mutated(mutants_xǁEquipmentLoadoutǁ_find_item__mutmut)
    def _find_item(self, item_id: str) -> InventoryItemBase:
        for collection in (self.weapons, self.armor, self.wondrous_items):
            for item in collection:
                if item.id == item_id:
                    return item
        raise DomainInvariantError(f"Equipment item not found: {item_id}")

    def xǁEquipmentLoadoutǁ_find_item__mutmut_orig(self, item_id: str) -> InventoryItemBase:
        for collection in (self.weapons, self.armor, self.wondrous_items):
            for item in collection:
                if item.id == item_id:
                    return item
        raise DomainInvariantError(f"Equipment item not found: {item_id}")

    def xǁEquipmentLoadoutǁ_find_item__mutmut_1(self, item_id: str) -> InventoryItemBase:
        for collection in (self.weapons, self.armor, self.wondrous_items):
            for item in collection:
                if item.id != item_id:
                    return item
        raise DomainInvariantError(f"Equipment item not found: {item_id}")

    def xǁEquipmentLoadoutǁ_find_item__mutmut_2(self, item_id: str) -> InventoryItemBase:
        for collection in (self.weapons, self.armor, self.wondrous_items):
            for item in collection:
                if item.id == item_id:
                    return item
        raise DomainInvariantError(None)

mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_1'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_1') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_2'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_2') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_3'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_3') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_4'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_4') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_5'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_5') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_6'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_6') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_7'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_7') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_8'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_8') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_9'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_9') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_10'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_10') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁset_attuned__mutmut['xǁEquipmentLoadoutǁset_attuned__mutmut_11'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁset_attuned__mutmut_11') # type: ignore # mutmut generated

mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_1'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_1') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_2'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_2') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_3'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_3') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_4'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_4') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_5'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_5') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_6'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_6') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_7'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_7') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_8'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_8') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_9'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_9') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_10'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_10') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_11'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_11') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_12'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_12') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_13'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_13') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_14'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_14') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_15'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_15') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_16'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_16') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_17'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_17') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_18'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_18') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_19'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_19') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_20'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_20') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_21'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_21') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_22'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_22') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_23'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_23') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_24'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_24') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_25'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_25') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_26'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_26') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁequip_armor__mutmut['xǁEquipmentLoadoutǁequip_armor__mutmut_27'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁequip_armor__mutmut_27') # type: ignore # mutmut generated

mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_1'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_1') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_2'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_2') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_3'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_3') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_4'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_4') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_5'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_5') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_6'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_6') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_7'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_7') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_8'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_8') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_9'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_9') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_10'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_10') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_11'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_11') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_12'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_12') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_13'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_13') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_14'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_14') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_15'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_15') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_16'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_16') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_17'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_17') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁcompute_armor_class__mutmut['xǁEquipmentLoadoutǁcompute_armor_class__mutmut_18'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁcompute_armor_class__mutmut_18') # type: ignore # mutmut generated

mutants_xǁEquipmentLoadoutǁ_find_item__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁ_find_item__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁ_find_item__mutmut['xǁEquipmentLoadoutǁ_find_item__mutmut_1'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁ_find_item__mutmut_1') # type: ignore # mutmut generated
mutants_xǁEquipmentLoadoutǁ_find_item__mutmut['xǁEquipmentLoadoutǁ_find_item__mutmut_2'] = _mutmut_get_class_attribute(EquipmentLoadout, 'xǁEquipmentLoadoutǁ_find_item__mutmut_2') # type: ignore # mutmut generated
