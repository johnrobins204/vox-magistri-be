from __future__ import annotations

from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel, new_domain_id
from app.models.inventory.base import InventoryItemBase
from app.models.inventory.consumables import ConsumableItem
from app.models.inventory.equipment import EquipmentLoadout
from app.models.inventory.quest_items import QuestItem

EncumbranceState = Literal["unencumbered", "encumbered", "heavily_encumbered", "over_capacity"]


class ContainerItem(MutableDomainModel):
    """Backpack, pouch, chest, or extradimensional bag (e.g. Bag of Holding)."""

    id: str = Field(default_factory=lambda: new_domain_id("bag"))
    item_slug: str = ""
    name: str = Field(min_length=1)
    tare_weight_lb: float = Field(default=0.0, ge=0.0)
    capacity_lb: float = Field(default=30.0, ge=0.0)
    # 1.0 = normal physical container; 0.0 = extradimensional (contents add 0 external weight)
    weight_reduction_factor: float = Field(default=1.0, ge=0.0, le=1.0)
    notes: str = ""


class InventoryLedger(MutableDomainModel):
    """Unified mutable inventory container for a character or party."""

    equipment: EquipmentLoadout = Field(default_factory=EquipmentLoadout)
    consumables: list[ConsumableItem] = Field(default_factory=list)
    general_items: list[InventoryItemBase] = Field(default_factory=list)
    quest_items: list[QuestItem] = Field(default_factory=list)
    containers: list[ContainerItem] = Field(default_factory=list)

    def all_loose_items(self) -> list[InventoryItemBase]:
        return [*self.consumables, *self.general_items, *self.quest_items]

    def container_contents_weight_lb(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id == container_id
            ),
            2,
        )

    def move_item_to_container(self, item_id: str, container_id: str | None) -> None:
        target_item = next(
            (i for i in self.all_loose_items() if i.id == item_id), None
        )
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    @property
    def total_carried_weight_lb(self) -> float:
        container_map = {c.id: c for c in self.containers}
        total = self.equipment.total_weight_lb

        # Add tare weight of each container
        for container in self.containers:
            total += container.tare_weight_lb

        # Add loose items scaled by their container's weight_reduction_factor
        for item in self.all_loose_items():
            if item.container_id and item.container_id in container_map:
                factor = container_map[item.container_id].weight_reduction_factor
                total += item.total_weight_lb * factor
            else:
                total += item.total_weight_lb

        return round(total, 2)

    def encumbrance_status(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"
