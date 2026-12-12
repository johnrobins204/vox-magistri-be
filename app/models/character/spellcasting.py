from __future__ import annotations

from pydantic import Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.character.ability import AbilityName


class SpellSlotPool(MutableDomainModel):
    """Tracks max and expended spell slots for a single slot level."""

    slot_level: int = Field(ge=1, le=9)
    max_slots: int = Field(default=0, ge=0, le=10)
    used_slots: int = Field(default=0, ge=0, le=10)

    @model_validator(mode="after")
    def _validate_used_slots(self) -> SpellSlotPool:
        if self.used_slots > self.max_slots:
            raise DomainInvariantError("Used spell slots cannot exceed maximum slots")
        return self

    @property
    def remaining(self) -> int:
        return max(0, self.max_slots - self.used_slots)

    def expend(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots += 1

    def restore_all(self) -> None:
        self.used_slots = 0


class KnownSpell(MutableDomainModel):
    spell_slug: str = Field(
        min_length=1,
        max_length=64,
        pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$",
    )
    prepared: bool = False
    always_prepared: bool = False


class SpellcastingProfile(MutableDomainModel):
    """Mutable spellcasting state: slots, pact magic, known/prepared spells, DC."""

    spellcasting_ability: AbilityName | None = None
    slots: dict[int, SpellSlotPool] = Field(default_factory=dict)
    pact_slots: SpellSlotPool | None = None
    spells: list[KnownSpell] = Field(default_factory=list)

    dc_bonus: int = 0
    attack_bonus: int = 0

    @model_validator(mode="after")
    def _validate_profile(self) -> SpellcastingProfile:
        for key, pool in self.slots.items():
            if key != pool.slot_level:
                raise DomainInvariantError(
                    f"Spell slot key {key} does not match pool level {pool.slot_level}"
                )
        slugs = [spell.spell_slug for spell in self.spells]
        if len(slugs) != len(set(slugs)):
            raise DomainInvariantError("Spellcasting profile contains duplicate spells")
        return self

    def set_slot_max(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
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
