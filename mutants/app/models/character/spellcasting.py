from __future__ import annotations

from pydantic import Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.character.ability import AbilityName
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁSpellSlotPoolǁexpend__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁrestore_all__mutmut: MutantDict = {}  # type: ignore # mutmut generated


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

    @_mutmut_mutated(mutants_xǁSpellSlotPoolǁexpend__mutmut)
    def expend(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots += 1

    def xǁSpellSlotPoolǁexpend__mutmut_orig(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots += 1

    def xǁSpellSlotPoolǁexpend__mutmut_1(self) -> None:
        if self.remaining <= 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots += 1

    def xǁSpellSlotPoolǁexpend__mutmut_2(self) -> None:
        if self.remaining < 2:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots += 1

    def xǁSpellSlotPoolǁexpend__mutmut_3(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(None)
        self.used_slots += 1

    def xǁSpellSlotPoolǁexpend__mutmut_4(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots = 1

    def xǁSpellSlotPoolǁexpend__mutmut_5(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots -= 1

    def xǁSpellSlotPoolǁexpend__mutmut_6(self) -> None:
        if self.remaining < 1:
            raise DomainInvariantError(f"No level {self.slot_level} spell slots remaining")
        self.used_slots += 2

    @_mutmut_mutated(mutants_xǁSpellSlotPoolǁrestore_all__mutmut)
    def restore_all(self) -> None:
        self.used_slots = 0

    def xǁSpellSlotPoolǁrestore_all__mutmut_orig(self) -> None:
        self.used_slots = 0

    def xǁSpellSlotPoolǁrestore_all__mutmut_1(self) -> None:
        self.used_slots = None

    def xǁSpellSlotPoolǁrestore_all__mutmut_2(self) -> None:
        self.used_slots = 1

mutants_xǁSpellSlotPoolǁexpend__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁexpend__mutmut['xǁSpellSlotPoolǁexpend__mutmut_1'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁexpend__mutmut['xǁSpellSlotPoolǁexpend__mutmut_2'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁexpend__mutmut['xǁSpellSlotPoolǁexpend__mutmut_3'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁexpend__mutmut['xǁSpellSlotPoolǁexpend__mutmut_4'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁexpend__mutmut['xǁSpellSlotPoolǁexpend__mutmut_5'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁexpend__mutmut['xǁSpellSlotPoolǁexpend__mutmut_6'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁexpend__mutmut_6') # type: ignore # mutmut generated

mutants_xǁSpellSlotPoolǁrestore_all__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁrestore_all__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁrestore_all__mutmut['xǁSpellSlotPoolǁrestore_all__mutmut_1'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁrestore_all__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSpellSlotPoolǁrestore_all__mutmut['xǁSpellSlotPoolǁrestore_all__mutmut_2'] = _mutmut_get_class_attribute(SpellSlotPool, 'xǁSpellSlotPoolǁrestore_all__mutmut_2') # type: ignore # mutmut generated


class KnownSpell(MutableDomainModel):
    spell_slug: str = Field(
        min_length=1,
        max_length=64,
        pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$",
    )
    prepared: bool = False
    always_prepared: bool = False
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁrestore_short_rest__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁrestore_long_rest__mutmut: MutantDict = {}  # type: ignore # mutmut generated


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

    @_mutmut_mutated(mutants_xǁSpellcastingProfileǁset_slot_max__mutmut)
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

    def xǁSpellcastingProfileǁset_slot_max__mutmut_orig(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_1(self, slot_level: int, max_slots: int) -> None:
        pool = None
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_2(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(None)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_3(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is not None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_4(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = None
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_5(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=None, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_6(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=None, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_7(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=None
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_8(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_9(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_10(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_11(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=1
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_12(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots <= pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_13(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError(None)
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_14(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("XXMaximum spell slots cannot be below already-used slotsXX")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_15(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("maximum spell slots cannot be below already-used slots")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_16(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("MAXIMUM SPELL SLOTS CANNOT BE BELOW ALREADY-USED SLOTS")
            pool.max_slots = max_slots

    def xǁSpellcastingProfileǁset_slot_max__mutmut_17(self, slot_level: int, max_slots: int) -> None:
        pool = self.slots.get(slot_level)
        if pool is None:
            self.slots[slot_level] = SpellSlotPool(
                slot_level=slot_level, max_slots=max_slots, used_slots=0
            )
        else:
            if max_slots < pool.used_slots:
                raise DomainInvariantError("Maximum spell slots cannot be below already-used slots")
            pool.max_slots = None

    @_mutmut_mutated(mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut)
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

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_orig(self, slot_level: int, *, use_pact: bool = False) -> None:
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

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_1(self, slot_level: int, *, use_pact: bool = True) -> None:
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

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_2(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level != 0:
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

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_3(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 1:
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

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_4(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is not None:
                raise DomainInvariantError("Character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_5(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError(None)
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_6(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("XXCharacter has no pact magic slotsXX")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_7(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_8(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("CHARACTER HAS NO PACT MAGIC SLOTS")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_9(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("Character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = None
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_10(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("Character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = self.slots.get(None)
        if pool is None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_11(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("Character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is not None:
            raise DomainInvariantError(f"Character has no level {slot_level} spell slots")
        pool.expend()

    def xǁSpellcastingProfileǁcast_with_slot__mutmut_12(self, slot_level: int, *, use_pact: bool = False) -> None:
        if slot_level == 0:
            return
        if use_pact:
            if self.pact_slots is None:
                raise DomainInvariantError("Character has no pact magic slots")
            self.pact_slots.expend()
            return
        pool = self.slots.get(slot_level)
        if pool is None:
            raise DomainInvariantError(None)
        pool.expend()

    @_mutmut_mutated(mutants_xǁSpellcastingProfileǁrestore_short_rest__mutmut)
    def restore_short_rest(self) -> None:
        if self.pact_slots is not None:
            self.pact_slots.restore_all()

    def xǁSpellcastingProfileǁrestore_short_rest__mutmut_orig(self) -> None:
        if self.pact_slots is not None:
            self.pact_slots.restore_all()

    def xǁSpellcastingProfileǁrestore_short_rest__mutmut_1(self) -> None:
        if self.pact_slots is None:
            self.pact_slots.restore_all()

    @_mutmut_mutated(mutants_xǁSpellcastingProfileǁrestore_long_rest__mutmut)
    def restore_long_rest(self) -> None:
        for pool in self.slots.values():
            pool.restore_all()
        if self.pact_slots is not None:
            self.pact_slots.restore_all()

    def xǁSpellcastingProfileǁrestore_long_rest__mutmut_orig(self) -> None:
        for pool in self.slots.values():
            pool.restore_all()
        if self.pact_slots is not None:
            self.pact_slots.restore_all()

    def xǁSpellcastingProfileǁrestore_long_rest__mutmut_1(self) -> None:
        for pool in self.slots.values():
            pool.restore_all()
        if self.pact_slots is None:
            self.pact_slots.restore_all()

mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_1'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_2'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_3'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_4'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_5'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_6'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_7'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_8'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_9'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_10'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_11'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_12'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_13'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_14'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_15'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_16'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁset_slot_max__mutmut['xǁSpellcastingProfileǁset_slot_max__mutmut_17'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁset_slot_max__mutmut_17') # type: ignore # mutmut generated

mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_1'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_2'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_3'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_4'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_5'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_6'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_7'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_8'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_9'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_10'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_11'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁcast_with_slot__mutmut['xǁSpellcastingProfileǁcast_with_slot__mutmut_12'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁcast_with_slot__mutmut_12') # type: ignore # mutmut generated

mutants_xǁSpellcastingProfileǁrestore_short_rest__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁrestore_short_rest__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁrestore_short_rest__mutmut['xǁSpellcastingProfileǁrestore_short_rest__mutmut_1'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁrestore_short_rest__mutmut_1') # type: ignore # mutmut generated

mutants_xǁSpellcastingProfileǁrestore_long_rest__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁrestore_long_rest__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSpellcastingProfileǁrestore_long_rest__mutmut['xǁSpellcastingProfileǁrestore_long_rest__mutmut_1'] = _mutmut_get_class_attribute(SpellcastingProfile, 'xǁSpellcastingProfileǁrestore_long_rest__mutmut_1') # type: ignore # mutmut generated
