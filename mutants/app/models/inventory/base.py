from __future__ import annotations

from typing import Literal

from pydantic import Field

from app.models.base import MutableDomainModel, new_domain_id

ItemRarity = Literal[
    "common",
    "uncommon",
    "rare",
    "very_rare",
    "legendary",
    "artifact",
    "unique",
]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class InventoryItemBase(MutableDomainModel):
    """Shared mutable fields for all carried or stored items."""

    id: str = Field(default_factory=lambda: new_domain_id("item"))
    item_slug: str = ""
    name: str = Field(min_length=1)
    quantity: int = Field(default=1, ge=0)
    unit_weight_lb: float = Field(default=0.0, ge=0.0)
    unit_value_gp: float = Field(default=0.0, ge=0.0)
    rarity: ItemRarity = "common"
    magical: bool = False
    requires_attunement: bool = False
    attuned: bool = False
    container_id: str | None = None
    notes: str = ""

    @property
    def total_weight_lb(self) -> float:
        return round(self.quantity * self.unit_weight_lb, 2)

    @property
    def total_value_gp(self) -> float:
        return round(self.quantity * self.unit_value_gp, 2)
