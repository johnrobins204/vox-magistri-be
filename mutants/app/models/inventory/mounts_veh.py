from __future__ import annotations

from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel, new_domain_id

TransportKind = Literal["mount", "land_vehicle", "water_vehicle", "air_vehicle"]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁMountOrVehicleǁapply_damage__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class MountOrVehicle(MutableDomainModel):
    """Mutable mount or vehicle owned by a character or party."""

    id: str = Field(default_factory=lambda: new_domain_id("veh"))
    name: str = Field(min_length=1)
    kind: TransportKind = "mount"
    creature_slug: str = ""
    armor_class: int = Field(default=10, ge=0)
    max_hp: int = Field(default=15, ge=1)
    current_hp: int = Field(default=15, ge=0)
    speed_ft: int = Field(default=60, ge=0)
    carrying_capacity_lb: float = Field(default=480.0, ge=0.0)
    crew_required: int = Field(default=0, ge=0)
    passenger_capacity: int = Field(default=1, ge=0)
    stabled_location: str = ""
    notes: str = ""

    @_mutmut_mutated(mutants_xǁMountOrVehicleǁapply_damage__mutmut)
    def apply_damage(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_orig(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_1(self, amount: int) -> int:
        if amount <= 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_2(self, amount: int) -> int:
        if amount < 1:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_3(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(None)
        self.current_hp = max(0, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_4(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = None
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_5(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(None, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_6(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, None)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_7(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_8(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, )
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_9(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(1, self.current_hp - amount)
        return self.current_hp

    def xǁMountOrVehicleǁapply_damage__mutmut_10(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, self.current_hp + amount)
        return self.current_hp

    @_mutmut_mutated(mutants_xǁMountOrVehicleǁheal__mutmut)
    def heal(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_orig(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_1(self, amount: int) -> int:
        if amount <= 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_2(self, amount: int) -> int:
        if amount < 1:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_3(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(None)
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_4(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = None
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_5(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = None
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_6(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(None, self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_7(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, None)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_8(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.current_hp + amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_9(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, )
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_10(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp - amount)
        return self.current_hp - before

    def xǁMountOrVehicleǁheal__mutmut_11(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp + before

mutants_xǁMountOrVehicleǁapply_damage__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_1'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_1') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_2'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_2') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_3'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_3') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_4'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_4') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_5'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_5') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_6'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_6') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_7'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_7') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_8'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_8') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_9'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_9') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁapply_damage__mutmut['xǁMountOrVehicleǁapply_damage__mutmut_10'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁapply_damage__mutmut_10') # type: ignore # mutmut generated

mutants_xǁMountOrVehicleǁheal__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_1'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_1') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_2'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_2') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_3'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_3') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_4'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_4') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_5'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_5') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_6'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_6') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_7'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_7') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_8'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_8') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_9'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_9') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_10'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_10') # type: ignore # mutmut generated
mutants_xǁMountOrVehicleǁheal__mutmut['xǁMountOrVehicleǁheal__mutmut_11'] = _mutmut_get_class_attribute(MountOrVehicle, 'xǁMountOrVehicleǁheal__mutmut_11') # type: ignore # mutmut generated
