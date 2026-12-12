from __future__ import annotations

from pydantic import Field

from app.models.base import MutableDomainModel, new_domain_id
from app.models.inventory.treasure import Treasure
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class StrongholdFacility(MutableDomainModel):
    id: str = Field(default_factory=lambda: new_domain_id("fac"))
    name: str = Field(min_length=1)
    facility_type: str = ""
    tier: int = Field(default=1, ge=1, le=5)
    operational: bool = True
    notes: str = ""


class HirelingRetainer(MutableDomainModel):
    id: str = Field(default_factory=lambda: new_domain_id("hire"))
    name: str = Field(min_length=1)
    role: str = ""
    wage_gp_per_day: float = Field(default=0.2, ge=0.0)
    loyalty: int = Field(default=10, ge=0, le=20)
    notes: str = ""


class StrongholdAsset(MutableDomainModel):
    """Bastion, tavern, keep, or guildhall controlled by the party or character."""

    id: str = Field(default_factory=lambda: new_domain_id("hold"))
    name: str = Field(min_length=1)
    asset_type: str = "bastion"
    location: str = ""
    treasury: Treasure = Field(default_factory=Treasure)
    upkeep_gp_per_tenday: float = Field(default=0.0, ge=0.0)
    facilities: list[StrongholdFacility] = Field(default_factory=list)
    retainers: list[HirelingRetainer] = Field(default_factory=list)
    notes: str = ""

    @property
    def daily_retainer_wage_gp(self) -> float:
        return round(sum(r.wage_gp_per_day for r in self.retainers), 2)
