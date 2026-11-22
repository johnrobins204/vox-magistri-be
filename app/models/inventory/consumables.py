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


class ConsumableItem(InventoryItemBase):
    """Stackable consumable item with quantity decrement helper."""

    consumable_category: ConsumableCategory = "other"
    effect_summary: str = ""
    heal_dice: str = ""
    spell_slug: str = ""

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
