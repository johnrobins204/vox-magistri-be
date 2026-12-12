from __future__ import annotations

import math
from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel

RechargeTrigger = Literal["none", "short_rest", "long_rest", "dawn", "turn"]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁClassLevelǁspend_hit_die__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class ClassLevel(MutableDomainModel):
    """Single class track supporting single-class and multiclass characters."""

    class_slug: str = Field(min_length=1)
    subclass_slug: str = ""
    level: int = Field(default=1, ge=1, le=20)
    hit_die_sides: int = Field(default=8, ge=4, le=12)
    hit_dice_used: int = Field(default=0, ge=0)

    @property
    def hit_dice_remaining(self) -> int:
        return max(0, self.level - self.hit_dice_used)

    @_mutmut_mutated(mutants_xǁClassLevelǁspend_hit_die__mutmut)
    def spend_hit_die(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_orig(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_1(self, count: int = 2) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_2(self, count: int = 1) -> None:
        if count <= 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_3(self, count: int = 1) -> None:
        if count < 2:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_4(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError(None)
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_5(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("XXMust spend at least 1 hit dieXX")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_6(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_7(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("MUST SPEND AT LEAST 1 HIT DIE")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_8(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining <= count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_9(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(None)
        self.hit_dice_used += count

    def xǁClassLevelǁspend_hit_die__mutmut_10(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used = count

    def xǁClassLevelǁspend_hit_die__mutmut_11(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used -= count

    @_mutmut_mutated(mutants_xǁClassLevelǁrecover_hit_dice__mutmut)
    def recover_hit_dice(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_orig(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_1(self, count: int) -> int:
        if count <= 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_2(self, count: int) -> int:
        if count < 1:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_3(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError(None)
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_4(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("XXRecovery count cannot be negativeXX")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_5(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_6(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("RECOVERY COUNT CANNOT BE NEGATIVE")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_7(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = None
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_8(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(None, count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_9(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, None)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_10(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(count)
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_11(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, )
        self.hit_dice_used -= restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_12(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used = restored
        return restored

    def xǁClassLevelǁrecover_hit_dice__mutmut_13(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used += restored
        return restored

mutants_xǁClassLevelǁspend_hit_die__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_1'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_1') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_2'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_2') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_3'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_3') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_4'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_4') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_5'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_5') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_6'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_6') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_7'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_7') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_8'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_8') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_9'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_9') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_10'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_10') # type: ignore # mutmut generated
mutants_xǁClassLevelǁspend_hit_die__mutmut['xǁClassLevelǁspend_hit_die__mutmut_11'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁspend_hit_die__mutmut_11') # type: ignore # mutmut generated

mutants_xǁClassLevelǁrecover_hit_dice__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_1'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_1') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_2'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_2') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_3'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_3') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_4'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_4') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_5'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_5') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_6'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_6') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_7'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_7') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_8'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_8') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_9'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_9') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_10'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_10') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_11'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_11') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_12'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_12') # type: ignore # mutmut generated
mutants_xǁClassLevelǁrecover_hit_dice__mutmut['xǁClassLevelǁrecover_hit_dice__mutmut_13'] = _mutmut_get_class_attribute(ClassLevel, 'xǁClassLevelǁrecover_hit_dice__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class CharacterProgression(MutableDomainModel):
    """Tracks class levels, XP, feats, and limited-use features."""

    classes: list[ClassLevel] = Field(default_factory=list)
    xp: int = Field(default=0, ge=0)
    milestone_leveling: bool = True
    feats: list[str] = Field(default_factory=list)

    @property
    def total_level(self) -> int:
        if not self.classes:
            return 1
        return min(20, sum(c.level for c in self.classes))

    @property
    def proficiency_bonus(self) -> int:
        return math.ceil(self.total_level / 4) + 1

    @property
    def primary_class_slug(self) -> str:
        return self.classes[0].class_slug if self.classes else ""

    @_mutmut_mutated(mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut)
    def add_or_advance_class(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_orig(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_1(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 9,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_2(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "XXXX",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_3(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = None
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_4(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(None)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_5(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total > 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_6(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 21:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_7(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError(None)
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_8(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("XXCharacter is already at maximum level 20XX")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_9(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_10(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("CHARACTER IS ALREADY AT MAXIMUM LEVEL 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_11(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug != class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_12(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level = 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_13(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level -= 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_14(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 2
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_15(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = None
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_16(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = None
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_17(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=None,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_18(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=None,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_19(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=None,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_20(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=None,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_21(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_22(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_23(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_24(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_25(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=2,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def xǁCharacterProgressionǁadd_or_advance_class__mutmut_26(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(None)
        return created

mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_1'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_2'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_3'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_4'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_5'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_6'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_7'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_8'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_9'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_10'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_11'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_12'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_13'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_14'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_15'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_16'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_17'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_18'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_19'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_20'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_21'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_22'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_23'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_24'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_25'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCharacterProgressionǁadd_or_advance_class__mutmut['xǁCharacterProgressionǁadd_or_advance_class__mutmut_26'] = _mutmut_get_class_attribute(CharacterProgression, 'xǁCharacterProgressionǁadd_or_advance_class__mutmut_26') # type: ignore # mutmut generated
