from __future__ import annotations

from typing import Literal, Self

from pydantic import Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁPersistentResourceǁspend__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut: MutantDict = {}  # type: ignore # mutmut generated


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

    @_mutmut_mutated(mutants_xǁPersistentResourceǁspend__mutmut)
    def spend(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_orig(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_1(self, amount: int = 2) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_2(self, amount: int = 1) -> PersistentResource:
        if amount <= 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_3(self, amount: int = 1) -> PersistentResource:
        if amount < 2:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_4(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError(None)
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_5(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("XXresource amount must be positiveXX")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_6(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("RESOURCE AMOUNT MUST BE POSITIVE")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_7(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount >= self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_8(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError(None)
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_9(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("XXpersistent resource exhaustedXX")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_10(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("PERSISTENT RESOURCE EXHAUSTED")
        copied = self.model_copy(deep=True)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_11(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = None
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_12(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=None)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_13(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=False)
        copied.remaining -= amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_14(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining = amount
        return copied

    def xǁPersistentResourceǁspend__mutmut_15(self, amount: int = 1) -> PersistentResource:
        if amount < 1:
            raise DomainInvariantError("resource amount must be positive")
        if amount > self.remaining:
            raise DomainInvariantError("persistent resource exhausted")
        copied = self.model_copy(deep=True)
        copied.remaining += amount
        return copied

    @_mutmut_mutated(mutants_xǁPersistentResourceǁrestore_for__mutmut)
    def restore_for(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_orig(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_1(self, trigger: str) -> PersistentResource:
        copied = None
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_2(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=None)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_3(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=False)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_4(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = None
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_5(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger and (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_6(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on != trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_7(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" or self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_8(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger != "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_9(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "XXlong_restXX" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_10(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "LONG_REST" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_11(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on != "short_rest"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_12(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "XXshort_restXX"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_13(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "SHORT_REST"
        )
        if matches:
            copied.remaining = copied.maximum
        return copied

    def xǁPersistentResourceǁrestore_for__mutmut_14(self, trigger: str) -> PersistentResource:
        copied = self.model_copy(deep=True)
        matches = self.recharge_on == trigger or (
            trigger == "long_rest" and self.recharge_on == "short_rest"
        )
        if matches:
            copied.remaining = None
        return copied

mutants_xǁPersistentResourceǁspend__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_1'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_1') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_2'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_2') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_3'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_3') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_4'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_4') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_5'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_5') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_6'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_6') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_7'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_7') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_8'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_8') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_9'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_9') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_10'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_10') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_11'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_11') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_12'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_12') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_13'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_13') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_14'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_14') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁspend__mutmut['xǁPersistentResourceǁspend__mutmut_15'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁspend__mutmut_15') # type: ignore # mutmut generated

mutants_xǁPersistentResourceǁrestore_for__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_1'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_1') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_2'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_2') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_3'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_3') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_4'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_4') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_5'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_5') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_6'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_6') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_7'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_7') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_8'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_8') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_9'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_9') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_10'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_10') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_11'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_11') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_12'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_12') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_13'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_13') # type: ignore # mutmut generated
mutants_xǁPersistentResourceǁrestore_for__mutmut['xǁPersistentResourceǁrestore_for__mutmut_14'] = _mutmut_get_class_attribute(PersistentResource, 'xǁPersistentResourceǁrestore_for__mutmut_14') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class PersistentResourceState(MutableDomainModel):
    """Canonical limited-use state shared by Character and NPC actors."""

    features: dict[str, PersistentResource] = Field(default_factory=dict)
    inventory_charges: dict[str, PersistentResource] = Field(default_factory=dict)

    @_mutmut_mutated(mutants_xǁPersistentResourceStateǁspend__mutmut)
    def spend(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_orig(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_1(self, resource_id: str, amount: int = 2) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_2(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = None
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_3(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=None)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_4(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=False)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_5(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = None
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_6(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if (resource_id in copied.features) and False else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_7(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if (resource_id in copied.features) or True else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_8(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id not in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_9(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_10(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError(None)
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_11(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("XXunregistered persistent resourceXX")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_12(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("UNREGISTERED PERSISTENT RESOURCE")
        collection[resource_id] = collection[resource_id].spend(amount)
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_13(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = None
        return copied

    def xǁPersistentResourceStateǁspend__mutmut_14(self, resource_id: str, amount: int = 1) -> PersistentResourceState:
        copied = self.model_copy(deep=True)
        collection = copied.features if resource_id in copied.features else copied.inventory_charges
        if resource_id not in collection:
            raise DomainInvariantError("unregistered persistent resource")
        collection[resource_id] = collection[resource_id].spend(None)
        return copied

    @_mutmut_mutated(mutants_xǁPersistentResourceStateǁrecharge__mutmut)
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

    def xǁPersistentResourceStateǁrecharge__mutmut_orig(self, trigger: str) -> PersistentResourceState:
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

    def xǁPersistentResourceStateǁrecharge__mutmut_1(self, trigger: str) -> PersistentResourceState:
        if trigger in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_2(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"XXturnXX", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_3(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"TURN", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_4(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "XXdawnXX", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_5(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "DAWN", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_6(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "XXshort_restXX", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_7(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "SHORT_REST", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_8(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "XXlong_restXX"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_9(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "LONG_REST"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_10(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError(None)
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_11(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("XXinvalid recharge triggerXX")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_12(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("INVALID RECHARGE TRIGGER")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_13(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = None
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_14(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=None)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_15(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=False)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_16(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = None
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_17(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(None) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(trigger) for name, state in copied.inventory_charges.items()
        }
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_18(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = None
        return copied

    def xǁPersistentResourceStateǁrecharge__mutmut_19(self, trigger: str) -> PersistentResourceState:
        if trigger not in {"turn", "dawn", "short_rest", "long_rest"}:
            raise ValueError("invalid recharge trigger")
        copied = self.model_copy(deep=True)
        copied.features = {
            name: state.restore_for(trigger) for name, state in copied.features.items()
        }
        copied.inventory_charges = {
            name: state.restore_for(None) for name, state in copied.inventory_charges.items()
        }
        return copied

    @_mutmut_mutated(mutants_xǁPersistentResourceStateǁremaining__mutmut)
    def remaining(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_orig(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_1(self, resource_id: str) -> int:
        state = None
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_2(self, resource_id: str) -> int:
        state = self.features.get(resource_id) and self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_3(self, resource_id: str) -> int:
        state = self.features.get(None) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_4(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(None)
        if state is None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_5(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is not None:
            raise DomainInvariantError("unregistered persistent resource")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_6(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError(None)
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_7(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("XXunregistered persistent resourceXX")
        return state.remaining

    def xǁPersistentResourceStateǁremaining__mutmut_8(self, resource_id: str) -> int:
        state = self.features.get(resource_id) or self.inventory_charges.get(resource_id)
        if state is None:
            raise DomainInvariantError("UNREGISTERED PERSISTENT RESOURCE")
        return state.remaining

mutants_xǁPersistentResourceStateǁspend__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_1'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_1') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_2'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_2') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_3'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_3') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_4'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_4') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_5'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_5') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_6'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_6') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_7'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_7') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_8'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_8') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_9'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_9') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_10'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_10') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_11'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_11') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_12'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_12') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_13'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_13') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁspend__mutmut['xǁPersistentResourceStateǁspend__mutmut_14'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁspend__mutmut_14') # type: ignore # mutmut generated

mutants_xǁPersistentResourceStateǁrecharge__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_1'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_1') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_2'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_2') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_3'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_3') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_4'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_4') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_5'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_5') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_6'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_6') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_7'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_7') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_8'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_8') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_9'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_9') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_10'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_10') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_11'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_11') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_12'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_12') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_13'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_13') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_14'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_14') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_15'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_15') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_16'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_16') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_17'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_17') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_18'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_18') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁrecharge__mutmut['xǁPersistentResourceStateǁrecharge__mutmut_19'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁrecharge__mutmut_19') # type: ignore # mutmut generated

mutants_xǁPersistentResourceStateǁremaining__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_1'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_1') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_2'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_2') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_3'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_3') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_4'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_4') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_5'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_5') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_6'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_6') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_7'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_7') # type: ignore # mutmut generated
mutants_xǁPersistentResourceStateǁremaining__mutmut['xǁPersistentResourceStateǁremaining__mutmut_8'] = _mutmut_get_class_attribute(PersistentResourceState, 'xǁPersistentResourceStateǁremaining__mutmut_8') # type: ignore # mutmut generated
