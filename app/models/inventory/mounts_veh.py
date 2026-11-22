from __future__ import annotations

from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel, new_domain_id

TransportKind = Literal["mount", "land_vehicle", "water_vehicle", "air_vehicle"]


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

    def apply_damage(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        self.current_hp = max(0, self.current_hp - amount)
        return self.current_hp

    def heal(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before
