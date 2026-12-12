from __future__ import annotations

from typing import Literal, Self

from pydantic import Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel


class PersistentResource(MutableDomainModel):
    """One bounded, typed limited-use resource."""

    remaining: int = Field(ge=0)
    maximum: int = Field(ge=0)
    recharge_on: Literal["none", "turn", "dawn", "short_rest", "long_rest"] = "none"

    @model_validator(mode="after")
    def _validate_bounds(self) -> Self:
        if self.remaining > self.maximum:
            raise ValueError("remaining resource count cannot exceed maximum")
        return self

    def spend(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def restore_for(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied


class PersistentResourceState(MutableDomainModel):
    """Canonical limited-use state shared by Character and NPC actors."""

    features: dict[str, PersistentResource] = Field(default_factory=dict)
    inventory_charges: dict[str, PersistentResource] = Field(default_factory=dict)

    def spend(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def recharge(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def remaining(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining
