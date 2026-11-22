from __future__ import annotations

from typing import Literal

from pydantic import Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.character.identity import AbilityName

CasterProgressionType = Literal["none", "full", "half", "third", "pact"]


class SpellSlotPool(MutableDomainModel):
    """Tracks max and expended spell slots for a single slot level."""

    slot_level: int = Field(ge=1, le=9)
    max_slots: int = Field(default=0, ge=0, le=10)
    used_slots: int = Field(default=0, ge=0, le=10)

    @model_validator(mode="after")
    def _clamp_used(self) -> SpellSlotPool:
        if self.used_slots > self.max_slots:
            self.used_slots = self.max_slots
        return self

    @property
    def remaining(self) -> int:
        return max(0, self.max_slots - self.used_slots)

    def expend(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(
                f"No level {self.slot_level} spell slots remaining"
            )
        self.used_slots += 1

    def restore_all(self) -> None:
        self.used_slots = 0


class KnownSpell(MutableDomainModel):
    """A spell known, scribed, or prepared by a character."""

    spell_slug: str = Field(min_length=1)
    name: str = Field(min_length=1)
    level: int = Field(default=0, ge=0, le=9)
    prepared: bool = True
    always_prepared: bool = False
    ritual: bool = False
    concentration: bool = False


class SpellcastingProfile(MutableDomainModel):
    """Mutable spellcasting state: slots, pact magic, known/prepared spells, DC."""

    caster_type: CasterProgressionType = "none"
    spellcasting_ability: AbilityName | None = None
    slots: dict[int, SpellSlotPool] = Field(default_factory=dict)
    pact_slots: SpellSlotPool | None = None
    spells: list[KnownSpell] = Field(default_factory=list)
    dc_bonus: int = 0
    attack_bonus: int = 0

    def spell_save_dc(self, ability_mod: int, proficiency_bonus: int) -> int:
        return 8 + proficiency_bonus + ability_mod + self.dc_bonus

    def spell_attack_bonus(self, ability_mod: int, proficiency_bonus: int) -> int:
        return proficiency_bonus + ability_mod + self.attack_bonus

    def set_slot_max(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            pool.max_slots = max_slots

    def cast_with_slot(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("Character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def restore_short_rest(self) -> None:
        if self.pact_slots is not None:
            self.pact_slots.restore_all()

    def restore_long_rest(self) -> None:
        for pool in self.slots.values():
            pool.restore_all()
        if self.pact_slots is not None:
            self.pact_slots.restore_all()
