from __future__ import annotations

from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel, new_domain_id
from app.models.inventory.base import InventoryItemBase
from app.models.inventory.consumables import ConsumableItem
from app.models.inventory.equipment import EquipmentLoadout
from app.models.inventory.quest_items import QuestItem

EncumbranceState = Literal["unencumbered", "encumbered", "heavily_encumbered", "over_capacity"]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class InventoryLedger(MutableDomainModel):
    """Unified mutable inventory container for a character or party."""

    equipment: EquipmentLoadout = Field(default_factory=EquipmentLoadout)
    consumables: list[ConsumableItem] = Field(default_factory=list)
    general_items: list[InventoryItemBase] = Field(default_factory=list)
    quest_items: list[QuestItem] = Field(default_factory=list)
    containers: list[ContainerItem] = Field(default_factory=list)

    def all_loose_items(self) -> list[InventoryItemBase]:
        return [*self.consumables, *self.general_items, *self.quest_items]

    @_mutmut_mutated(mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut)
    def container_contents_weight_lb(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id == container_id
            ),
            2,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_orig(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id == container_id
            ),
            2,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_1(self, container_id: str) -> float:
        return round(
            None,
            2,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_2(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id == container_id
            ),
            None,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_3(self, container_id: str) -> float:
        return round(
            2,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_4(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id == container_id
            ),
            )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_5(self, container_id: str) -> float:
        return round(
            sum(
                None
            ),
            2,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_6(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id != container_id
            ),
            2,
        )

    def xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_7(self, container_id: str) -> float:
        return round(
            sum(
                item.total_weight_lb
                for item in self.all_loose_items()
                if item.container_id == container_id
            ),
            3,
        )

    @_mutmut_mutated(mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut)
    def move_item_to_container(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_orig(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_1(self, item_id: str, container_id: str | None) -> None:
        target_item = None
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_2(self, item_id: str, container_id: str | None) -> None:
        target_item = next(None, None)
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_3(self, item_id: str, container_id: str | None) -> None:
        target_item = next(None)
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_4(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), )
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_5(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id != item_id), None)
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_6(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is not None:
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_7(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(None)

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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_8(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is None:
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

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_9(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = None
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_10(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next(None, None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_11(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next(None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_12(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), )
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_13(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id != container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_14(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is not None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_15(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(None)
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_16(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = None
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_17(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(None)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_18(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id == container_id:
                if current_load + target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_19(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load - target_item.total_weight_lb > container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_20(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
        if target_item is None:
            raise DomainInvariantError(f"Item not found in loose inventory: {item_id}")

        if container_id is not None:
            container = next((c for c in self.containers if c.id == container_id), None)
            if container is None:
                raise DomainInvariantError(f"Container not found: {container_id}")
            current_load = self.container_contents_weight_lb(container_id)
            if target_item.container_id != container_id:
                if current_load + target_item.total_weight_lb >= container.capacity_lb:
                    raise DomainInvariantError(
                        f"{container.name} capacity exceeded ({container.capacity_lb} lb)"
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_21(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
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
                        None
                    )

        target_item.container_id = container_id

    def xǁInventoryLedgerǁmove_item_to_container__mutmut_22(self, item_id: str, container_id: str | None) -> None:
        target_item = next((i for i in self.all_loose_items() if i.id == item_id), None)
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

        target_item.container_id = None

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

    @_mutmut_mutated(mutants_xǁInventoryLedgerǁencumbrance_status__mutmut)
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

    def xǁInventoryLedgerǁencumbrance_status__mutmut_orig(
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

    def xǁInventoryLedgerǁencumbrance_status__mutmut_1(
        self, strength_score: int, *, variant_rules: bool = True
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

    def xǁInventoryLedgerǁencumbrance_status__mutmut_2(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = None
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_3(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = None
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_4(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score / 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_5(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 16.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_6(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight >= max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_7(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "XXover_capacityXX"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_8(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "OVER_CAPACITY"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_9(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight >= strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_10(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score / 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_11(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 11.0:
                return "heavily_encumbered"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_12(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "XXheavily_encumberedXX"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_13(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "HEAVILY_ENCUMBERED"
            if weight > strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_14(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight >= strength_score * 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_15(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score / 5.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_16(
        self, strength_score: int, *, variant_rules: bool = False
    ) -> EncumbranceState:
        weight = self.total_carried_weight_lb
        max_capacity = strength_score * 15.0
        if weight > max_capacity:
            return "over_capacity"
        if variant_rules:
            if weight > strength_score * 10.0:
                return "heavily_encumbered"
            if weight > strength_score * 6.0:
                return "encumbered"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_17(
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
                return "XXencumberedXX"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_18(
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
                return "ENCUMBERED"
        return "unencumbered"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_19(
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
        return "XXunencumberedXX"

    def xǁInventoryLedgerǁencumbrance_status__mutmut_20(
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
        return "UNENCUMBERED"

mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_1'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_1') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_2'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_2') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_3'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_3') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_4'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_4') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_5'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_5') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_6'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_6') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut['xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_7'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁcontainer_contents_weight_lb__mutmut_7') # type: ignore # mutmut generated

mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_1'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_1') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_2'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_2') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_3'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_3') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_4'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_4') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_5'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_5') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_6'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_6') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_7'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_7') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_8'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_8') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_9'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_9') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_10'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_10') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_11'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_11') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_12'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_12') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_13'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_13') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_14'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_14') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_15'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_15') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_16'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_16') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_17'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_17') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_18'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_18') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_19'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_19') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_20'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_20') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_21'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_21') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁmove_item_to_container__mutmut['xǁInventoryLedgerǁmove_item_to_container__mutmut_22'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁmove_item_to_container__mutmut_22') # type: ignore # mutmut generated

mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_1'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_1') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_2'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_2') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_3'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_3') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_4'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_4') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_5'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_5') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_6'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_6') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_7'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_7') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_8'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_8') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_9'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_9') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_10'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_10') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_11'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_11') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_12'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_12') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_13'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_13') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_14'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_14') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_15'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_15') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_16'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_16') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_17'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_17') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_18'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_18') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_19'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_19') # type: ignore # mutmut generated
mutants_xǁInventoryLedgerǁencumbrance_status__mutmut['xǁInventoryLedgerǁencumbrance_status__mutmut_20'] = _mutmut_get_class_attribute(InventoryLedger, 'xǁInventoryLedgerǁencumbrance_status__mutmut_20') # type: ignore # mutmut generated
