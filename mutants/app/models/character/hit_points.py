from pydantic import Field

from app.models.base import MutableDomainModel
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class HitPoints(MutableDomainModel):
    current: int = Field(default=10, ge=0, le=999)
    maximum: int = Field(default=10, ge=1, le=999)
    temporary: int = Field(default=0, ge=0, le=999)
    hit_dice_current: dict[str, int] = Field(default_factory=dict)
    hit_dice_max: dict[str, int] = Field(default_factory=dict)
    death_successes: int = Field(default=0, ge=0, le=3)
    death_failures: int = Field(default=0, ge=0, le=3)
