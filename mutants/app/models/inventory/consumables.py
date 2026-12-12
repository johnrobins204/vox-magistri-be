from __future__ import annotations

from typing import Literal

from app.models.base import DomainInvariantError
from app.models.inventory.base import InventoryItemBase

ConsumableCategory = Literal[
    "potion",
    "scroll",
    "ammunition",
    "ration",
    "poison",
    "kit_supply",
    "other",
]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁConsumableItemǁconsume__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class ConsumableItem(InventoryItemBase):
    """Stackable consumable item with quantity decrement helper."""

    consumable_category: ConsumableCategory = "other"
    effect_summary: str = ""
    heal_dice: str = ""
    spell_slug: str = ""

    @_mutmut_mutated(mutants_xǁConsumableItemǁconsume__mutmut)
    def consume(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_orig(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_1(self, count: int = 2) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_2(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count <= 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_3(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 2:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_4(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError(None)
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_5(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("XXMust consume at least 1 unitXX")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_6(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_7(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("MUST CONSUME AT LEAST 1 UNIT")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_8(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity <= count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_9(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                None
            )
        self.quantity -= count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_10(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity = count
        return self.quantity

    def xǁConsumableItemǁconsume__mutmut_11(self, count: int = 1) -> int:
        """Consume count units and return remaining quantity."""
        if count < 1:
            raise DomainInvariantError("Must consume at least 1 unit")
        if self.quantity < count:
            raise DomainInvariantError(
                f"Insufficient {self.name}: need {count}, have {self.quantity}"
            )
        self.quantity += count
        return self.quantity

mutants_xǁConsumableItemǁconsume__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_1'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_1') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_2'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_2') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_3'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_3') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_4'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_4') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_5'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_5') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_6'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_6') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_7'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_7') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_8'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_8') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_9'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_9') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_10'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_10') # type: ignore # mutmut generated
mutants_xǁConsumableItemǁconsume__mutmut['xǁConsumableItemǁconsume__mutmut_11'] = _mutmut_get_class_attribute(ConsumableItem, 'xǁConsumableItemǁconsume__mutmut_11') # type: ignore # mutmut generated
