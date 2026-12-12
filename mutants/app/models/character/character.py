from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Literal
from uuid import uuid4

from pydantic import Field, field_validator, model_validator

from app.models.action_economy import PersistentEconomyProfile
from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.character.ability import AbilityScores
from app.models.character.hit_points import HitPoints
from app.models.character.identity import CharacterIdentity
from app.models.character.proficiencies import CharacterProficiencies
from app.models.character.progression import CharacterProgression
from app.models.character.skills import CharacterSkills
from app.models.character.spellcasting import SpellcastingProfile
from app.models.conditions import normalize_conditions
from app.models.inventory.containers import InventoryLedger
from app.models.inventory.mounts_veh import MountOrVehicle
from app.models.inventory.stronghold_assets import StrongholdAsset
from app.models.inventory.treasure import Treasure
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁCharacterǁgrant_temp_hp__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁto_session_payload__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_session_payload__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class Character(MutableDomainModel):
    """Mutable runtime character domain model aligned with ADR-0008 and ADR-0018."""

    id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=64)
    identity: CharacterIdentity = Field(default_factory=CharacterIdentity)
    proficiencies: CharacterProficiencies = Field(default_factory=CharacterProficiencies)
    hit_points: HitPoints = Field(default_factory=HitPoints)
    ac: int = Field(default=10, ge=0, le=30)
    abilities: AbilityScores = Field(default_factory=AbilityScores)
    conditions: list[str] = Field(default_factory=list, max_length=8)
    treasure: Treasure = Field(default_factory=Treasure)
    notes: str = Field(default="", max_length=4000)
    inventory: InventoryLedger = Field(default_factory=InventoryLedger)
    mounts_and_vehicles: list[MountOrVehicle] = Field(default_factory=list)
    strongholds: list[StrongholdAsset] = Field(default_factory=list)
    ruleset: Literal["5.5e"] = "5.5e"
    economy_profile: PersistentEconomyProfile = Field(default_factory=PersistentEconomyProfile)
    spellcasting: SpellcastingProfile = Field(default_factory=SpellcastingProfile)
    progression: CharacterProgression = Field(default_factory=CharacterProgression)
    skills: CharacterSkills = Field(default_factory=CharacterSkills)

    @field_validator("conditions", mode="before")
    @classmethod
    def _clean_conditions(cls, value: Any) -> list[str]:
        return normalize_conditions(value)

    @model_validator(mode="after")
    def _clamp_hp(self) -> Character:
        if self.hit_points.current > self.hit_points.maximum:
            self.hit_points.current = self.hit_points.maximum
        return self

    @property
    def proficiency_bonus(self) -> int:
        return self.progression.proficiency_bonus

    @_mutmut_mutated(mutants_xǁCharacterǁgrant_temp_hp__mutmut)
    def grant_temp_hp(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_orig(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_1(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount <= 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_2(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 1:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_3(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError(None)
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_4(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("XXtemp HP amount must be non-negativeXX")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_5(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp hp amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_6(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("TEMP HP AMOUNT MUST BE NON-NEGATIVE")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_7(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount >= self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

    def xǁCharacterǁgrant_temp_hp__mutmut_8(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = None
            self.touch()
        return self.hit_points.temporary

    @_mutmut_mutated(mutants_xǁCharacterǁtake_damage__mutmut)
    def take_damage(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_orig(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_1(self, amount: int) -> int:
        if amount <= 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_2(self, amount: int) -> int:
        if amount < 1:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_3(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(None)
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_4(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("XXdamage amount must be non-negativeXX")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_5(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("DAMAGE AMOUNT MUST BE NON-NEGATIVE")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_6(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount != 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_7(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 1:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_8(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 1
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_9(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = None
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_10(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary >= 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_11(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 1:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_12(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = None
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_13(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(None, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_14(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, None)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_15(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_16(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, )
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_17(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary = absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_18(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary += absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_19(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining = absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_20(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining += absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_21(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = None
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_22(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = None
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_23(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(None, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_24(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, None)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_25(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_26(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, )
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_27(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(1, self.hit_points.current - remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_28(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current + remaining)
        self.touch()
        return before - self.hit_points.current

    def xǁCharacterǁtake_damage__mutmut_29(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.hit_points.temporary > 0:
            absorbed = min(self.hit_points.temporary, remaining)
            self.hit_points.temporary -= absorbed
            remaining -= absorbed
        before = self.hit_points.current
        self.hit_points.current = max(0, self.hit_points.current - remaining)
        self.touch()
        return before + self.hit_points.current

    @_mutmut_mutated(mutants_xǁCharacterǁheal__mutmut)
    def heal(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_orig(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_1(self, amount: int) -> int:
        if amount <= 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_2(self, amount: int) -> int:
        if amount < 1:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_3(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(None)
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_4(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("XXheal amount must be non-negativeXX")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_5(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("HEAL AMOUNT MUST BE NON-NEGATIVE")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_6(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = None
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_7(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = None
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_8(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            None,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_9(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            None,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_10(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_11(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_12(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current - amount,
        )
        self.touch()
        return self.hit_points.current - before

    def xǁCharacterǁheal__mutmut_13(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hit_points.current
        self.hit_points.current = min(
            self.hit_points.maximum,
            self.hit_points.current + amount,
        )
        self.touch()
        return self.hit_points.current + before

    @_mutmut_mutated(mutants_xǁCharacterǁadd_condition__mutmut)
    def add_condition(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if not text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_orig(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if not text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_1(self, condition: str) -> None:
        text = None
        if not text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_2(self, condition: str) -> None:
        text = condition.strip()[:41].strip()
        if not text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_3(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_4(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if not text:
            return
        if any(None):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_5(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if not text:
            return
        if any(c.casefold() != text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def xǁCharacterǁadd_condition__mutmut_6(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if not text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = None
        self.touch()

    @_mutmut_mutated(mutants_xǁCharacterǁremove_condition__mutmut)
    def remove_condition(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_orig(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_1(self, condition: str) -> bool:
        target = None
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_2(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = None
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_3(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() == target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_4(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) != len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_5(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return True
        self.conditions = kept
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_6(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = None
        self.touch()
        return True

    def xǁCharacterǁremove_condition__mutmut_7(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return False

    @_mutmut_mutated(mutants_xǁCharacterǁto_session_payload__mutmut)
    def to_session_payload(self) -> dict[str, Any]:
        return self.model_dump(mode="json")

    def xǁCharacterǁto_session_payload__mutmut_orig(self) -> dict[str, Any]:
        return self.model_dump(mode="json")

    def xǁCharacterǁto_session_payload__mutmut_1(self) -> dict[str, Any]:
        return self.model_dump(mode=None)

    def xǁCharacterǁto_session_payload__mutmut_2(self) -> dict[str, Any]:
        return self.model_dump(mode="XXjsonXX")

    def xǁCharacterǁto_session_payload__mutmut_3(self) -> dict[str, Any]:
        return self.model_dump(mode="JSON")

    @classmethod
    @_mutmut_mutated(mutants_xǁCharacterǁfrom_session_payload__mutmut, is_classmethod = True)
    def from_session_payload(cls, raw: dict[str, Any]) -> Character:
        return cls.model_validate(raw)

    @classmethod
    def xǁCharacterǁfrom_session_payload__mutmut_orig(cls, raw: dict[str, Any]) -> Character:
        return cls.model_validate(raw)

    @classmethod
    def xǁCharacterǁfrom_session_payload__mutmut_1(cls, raw: dict[str, Any]) -> Character:
        return cls.model_validate(None)

    @_mutmut_mutated(mutants_xǁCharacterǁto_portable_document__mutmut)
    def to_portable_document(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_orig(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_1(
        self,
        *,
        revision: int = 2,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_2(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = None
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_3(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(None).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_4(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = None
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_5(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "XXformatXX": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_6(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "FORMAT": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_7(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "XXvox-characterXX",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_8(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "VOX-CHARACTER",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_9(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "XXformatVersionXX": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_10(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatversion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_11(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "FORMATVERSION": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_12(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 2,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_13(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "XXcharacterIdXX": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_14(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterid": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_15(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "CHARACTERID": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_16(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "XXrevisionXX": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_17(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "REVISION": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_18(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "XXrevisionXX": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_19(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "REVISION": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_20(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "XXcreatedAtXX": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_21(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdat": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_22(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "CREATEDAT": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_23(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at and now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_24(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "XXmodifiedAtXX": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_25(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedat": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_26(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "MODIFIEDAT": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_27(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at and now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_28(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "XXcharacterXX": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_29(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "CHARACTER": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_30(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "XXidXX": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_31(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "ID": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_32(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "XXidentityXX": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_33(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "IDENTITY": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_34(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode=None),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_35(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="XXjsonXX"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_36(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="JSON"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_37(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "XXproficienciesXX": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_38(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "PROFICIENCIES": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_39(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode=None),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_40(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="XXjsonXX"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_41(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="JSON"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_42(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "XXhitPointsXX": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_43(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitpoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_44(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "HITPOINTS": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_45(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode=None),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_46(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="XXjsonXX"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_47(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="JSON"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_48(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "XXacXX": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_49(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "AC": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_50(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "XXabilitiesXX": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_51(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "ABILITIES": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_52(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode=None),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_53(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="XXjsonXX"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_54(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="JSON"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_55(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "XXconditionsXX": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_56(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "CONDITIONS": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_57(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(None),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_58(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "XXtreasureXX": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_59(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "TREASURE": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_60(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode=None),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_61(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="XXjsonXX"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_62(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="JSON"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_63(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "XXnotesXX": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_64(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "NOTES": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_65(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "XXinventoryXX": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_66(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "INVENTORY": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_67(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode=None),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_68(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="XXjsonXX"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_69(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="JSON"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_70(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "XXmountsAndVehiclesXX": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_71(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsandvehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_72(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "MOUNTSANDVEHICLES": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_73(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode=None) for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_74(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="XXjsonXX") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_75(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="JSON") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_76(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "XXstrongholdsXX": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_77(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "STRONGHOLDS": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_78(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode=None) for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_79(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="XXjsonXX") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_80(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="JSON") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_81(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "XXrulesetXX": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_82(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "RULESET": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_83(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "XXeconomyProfileXX": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_84(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyprofile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_85(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "ECONOMYPROFILE": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_86(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode=None),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_87(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="XXjsonXX"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_88(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="JSON"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_89(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "XXspellcastingXX": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_90(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "SPELLCASTING": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_91(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode=None),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_92(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="XXjsonXX"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_93(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="JSON"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_94(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "XXprogressionXX": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_95(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "PROGRESSION": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_96(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode=None),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_97(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="XXjsonXX"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_98(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="JSON"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_99(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "XXskillsXX": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_100(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "SKILLS": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_101(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode=None),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_102(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="XXjsonXX"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_103(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="JSON"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_104(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "XXupdated_atXX": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_105(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "UPDATED_AT": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_106(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = None
        return doc

    def xǁCharacterǁto_portable_document__mutmut_107(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["XXextensionsXX"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_108(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["EXTENSIONS"] = dict(extensions)
        return doc

    def xǁCharacterǁto_portable_document__mutmut_109(
        self,
        *,
        revision: int = 1,
        created_at: str | None = None,
        modified_at: str | None = None,
        extensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        now = datetime.now(UTC).isoformat()
        doc: dict[str, Any] = {
            "format": "vox-character",
            "formatVersion": 1,
            "characterId": self.id,
            "revision": {
                "revision": revision,
                "createdAt": created_at or now,
                "modifiedAt": modified_at or now,
            },
            "character": {
                "id": self.id,
                "identity": self.identity.model_dump(mode="json"),
                "proficiencies": self.proficiencies.model_dump(mode="json"),
                "hitPoints": self.hit_points.model_dump(mode="json"),
                "ac": self.ac,
                "abilities": self.abilities.model_dump(mode="json"),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
                "inventory": self.inventory.model_dump(mode="json"),
                "mountsAndVehicles": [
                    item.model_dump(mode="json") for item in self.mounts_and_vehicles
                ],
                "strongholds": [item.model_dump(mode="json") for item in self.strongholds],
                "ruleset": self.ruleset,
                "economyProfile": self.economy_profile.model_dump(mode="json"),
                "spellcasting": self.spellcasting.model_dump(mode="json"),
                "progression": self.progression.model_dump(mode="json"),
                "skills": self.skills.model_dump(mode="json"),
                "updated_at": self.updated_at.isoformat(),
            },
        }
        if extensions:
            doc["extensions"] = dict(None)
        return doc

    @classmethod
    @_mutmut_mutated(mutants_xǁCharacterǁfrom_portable_document__mutmut, is_classmethod = True)
    def from_portable_document(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_orig(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_1(cls, doc: dict[str, Any]) -> Character:
        if isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_2(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError(None)
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_3(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("XXCharacter portable document must be an objectXX")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_4(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_5(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("CHARACTER PORTABLE DOCUMENT MUST BE AN OBJECT")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_6(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = None
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_7(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"XXformatXX", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_8(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"FORMAT", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_9(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "XXformatVersionXX", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_10(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatversion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_11(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "FORMATVERSION", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_12(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "XXcharacterIdXX", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_13(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterid", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_14(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "CHARACTERID", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_15(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "XXrevisionXX", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_16(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "REVISION", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_17(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "XXcharacterXX"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_18(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "CHARACTER"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_19(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(None) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_20(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_21(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required & {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_22(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"XXextensionsXX"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_23(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"EXTENSIONS"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_24(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError(None)
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_25(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("XXInvalid character portable document fieldsXX")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_26(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_27(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("INVALID CHARACTER PORTABLE DOCUMENT FIELDS")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_28(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["XXformatXX"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_29(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["FORMAT"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_30(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] == "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_31(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "XXvox-characterXX":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_32(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "VOX-CHARACTER":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_33(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError(None)
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_34(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("XXUnsupported character document formatXX")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_35(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_36(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("UNSUPPORTED CHARACTER DOCUMENT FORMAT")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_37(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["XXformatVersionXX"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_38(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatversion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_39(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["FORMATVERSION"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_40(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] == 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_41(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 2:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_42(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                None
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_43(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['XXformatVersionXX']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_44(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatversion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_45(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['FORMATVERSION']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_46(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = None
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_47(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["XXrevisionXX"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_48(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["REVISION"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_49(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) and set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_50(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_51(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(None) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_52(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) == {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_53(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "XXrevisionXX",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_54(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "REVISION",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_55(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "XXcreatedAtXX",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_56(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdat",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_57(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "CREATEDAT",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_58(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "XXmodifiedAtXX",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_59(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedat",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_60(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "MODIFIEDAT",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_61(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError(None)
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_62(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("XXInvalid character portable revisionXX")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_63(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_64(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("INVALID CHARACTER PORTABLE REVISION")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_65(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = None
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_66(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["XXcharacterXX"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_67(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["CHARACTER"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_68(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_69(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError(None)
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_70(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("XXCharacter portable payload must be an objectXX")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_71(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_72(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("CHARACTER PORTABLE PAYLOAD MUST BE AN OBJECT")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_73(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = None
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_74(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "XXidXX",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_75(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "ID",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_76(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "XXidentityXX",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_77(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "IDENTITY",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_78(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "XXproficienciesXX",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_79(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "PROFICIENCIES",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_80(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "XXhitPointsXX",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_81(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitpoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_82(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "HITPOINTS",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_83(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "XXacXX",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_84(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "AC",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_85(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "XXabilitiesXX",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_86(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "ABILITIES",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_87(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "XXconditionsXX",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_88(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "CONDITIONS",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_89(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "XXtreasureXX",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_90(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "TREASURE",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_91(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "XXnotesXX",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_92(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "NOTES",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_93(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "XXinventoryXX",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_94(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "INVENTORY",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_95(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "XXmountsAndVehiclesXX",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_96(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsandvehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_97(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "MOUNTSANDVEHICLES",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_98(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "XXstrongholdsXX",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_99(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "STRONGHOLDS",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_100(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "XXrulesetXX",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_101(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "RULESET",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_102(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "XXeconomyProfileXX",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_103(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyprofile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_104(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "ECONOMYPROFILE",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_105(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "XXspellcastingXX",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_106(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "SPELLCASTING",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_107(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "XXprogressionXX",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_108(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "PROGRESSION",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_109(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "XXskillsXX",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_110(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "SKILLS",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_111(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "XXupdated_atXX",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_112(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "UPDATED_AT",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_113(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(None) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_114(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) == portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_115(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError(None)
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_116(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("XXInvalid character portable payload fieldsXX")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_117(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_118(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("INVALID CHARACTER PORTABLE PAYLOAD FIELDS")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_119(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["XXcharacterIdXX"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_120(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterid"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_121(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["CHARACTERID"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_122(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] == raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_123(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["XXidXX"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_124(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["ID"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_125(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError(None)
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_126(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("XXPortable character id does not match payloadXX")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_127(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_128(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("PORTABLE CHARACTER ID DOES NOT MATCH PAYLOAD")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_129(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc or not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_130(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "XXextensionsXX" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_131(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "EXTENSIONS" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_132(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" not in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_133(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_134(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError(None)

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_135(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("XXPortable character extensions must be an objectXX")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_136(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_137(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("PORTABLE CHARACTER EXTENSIONS MUST BE AN OBJECT")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_138(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = None
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_139(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(None)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_140(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = None
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_141(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["XXhit_pointsXX"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_142(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["HIT_POINTS"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_143(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop(None)
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_144(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("XXhitPointsXX")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_145(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitpoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_146(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("HITPOINTS")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_147(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = None
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_148(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["XXmounts_and_vehiclesXX"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_149(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["MOUNTS_AND_VEHICLES"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_150(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop(None)
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_151(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("XXmountsAndVehiclesXX")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_152(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsandvehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_153(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("MOUNTSANDVEHICLES")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_154(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = None
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_155(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["XXeconomy_profileXX"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_156(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["ECONOMY_PROFILE"] = data.pop("economyProfile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_157(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop(None)
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_158(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("XXeconomyProfileXX")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_159(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyprofile")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_160(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("ECONOMYPROFILE")
        return cls.model_validate(data)

    @classmethod
    def xǁCharacterǁfrom_portable_document__mutmut_161(cls, doc: dict[str, Any]) -> Character:
        if not isinstance(doc, dict):
            raise DomainInvariantError("Character portable document must be an object")
        required = {"format", "formatVersion", "characterId", "revision", "character"}
        if set(doc) not in (required, required | {"extensions"}):
            raise DomainInvariantError("Invalid character portable document fields")
        if doc["format"] != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc["formatVersion"] != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc['formatVersion']}"
            )
        revision = doc["revision"]
        if not isinstance(revision, dict) or set(revision) != {
            "revision",
            "createdAt",
            "modifiedAt",
        }:
            raise DomainInvariantError("Invalid character portable revision")
        raw = doc["character"]
        if not isinstance(raw, dict):
            raise DomainInvariantError("Character portable payload must be an object")
        portable_fields = {
            "id",
            "identity",
            "proficiencies",
            "hitPoints",
            "ac",
            "abilities",
            "conditions",
            "treasure",
            "notes",
            "inventory",
            "mountsAndVehicles",
            "strongholds",
            "ruleset",
            "economyProfile",
            "spellcasting",
            "progression",
            "skills",
            "updated_at",
        }
        if set(raw) != portable_fields:
            raise DomainInvariantError("Invalid character portable payload fields")
        if doc["characterId"] != raw["id"]:
            raise DomainInvariantError("Portable character id does not match payload")
        if "extensions" in doc and not isinstance(doc["extensions"], dict):
            raise DomainInvariantError("Portable character extensions must be an object")

        data = dict(raw)
        data["hit_points"] = data.pop("hitPoints")
        data["mounts_and_vehicles"] = data.pop("mountsAndVehicles")
        data["economy_profile"] = data.pop("economyProfile")
        return cls.model_validate(None)

mutants_xǁCharacterǁgrant_temp_hp__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_7'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterǁgrant_temp_hp__mutmut['xǁCharacterǁgrant_temp_hp__mutmut_8'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁgrant_temp_hp__mutmut_8') # type: ignore # mutmut generated

mutants_xǁCharacterǁtake_damage__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_7'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_8'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_9'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_10'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_11'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_12'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_13'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_14'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_15'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_16'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_17'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_18'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_19'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_20'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_21'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_22'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_23'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_24'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_25'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_26'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_27'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_28'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCharacterǁtake_damage__mutmut['xǁCharacterǁtake_damage__mutmut_29'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁtake_damage__mutmut_29') # type: ignore # mutmut generated

mutants_xǁCharacterǁheal__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_7'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_8'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_9'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_10'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_11'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_12'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCharacterǁheal__mutmut['xǁCharacterǁheal__mutmut_13'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁheal__mutmut_13') # type: ignore # mutmut generated

mutants_xǁCharacterǁadd_condition__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut['xǁCharacterǁadd_condition__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut['xǁCharacterǁadd_condition__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut['xǁCharacterǁadd_condition__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut['xǁCharacterǁadd_condition__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut['xǁCharacterǁadd_condition__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁadd_condition__mutmut['xǁCharacterǁadd_condition__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁadd_condition__mutmut_6') # type: ignore # mutmut generated

mutants_xǁCharacterǁremove_condition__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterǁremove_condition__mutmut['xǁCharacterǁremove_condition__mutmut_7'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁremove_condition__mutmut_7') # type: ignore # mutmut generated

mutants_xǁCharacterǁto_session_payload__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_session_payload__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_session_payload__mutmut['xǁCharacterǁto_session_payload__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_session_payload__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_session_payload__mutmut['xǁCharacterǁto_session_payload__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_session_payload__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_session_payload__mutmut['xǁCharacterǁto_session_payload__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_session_payload__mutmut_3') # type: ignore # mutmut generated

mutants_xǁCharacterǁfrom_session_payload__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_session_payload__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_session_payload__mutmut['xǁCharacterǁfrom_session_payload__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_session_payload__mutmut_1') # type: ignore # mutmut generated

mutants_xǁCharacterǁto_portable_document__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_7'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_8'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_9'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_10'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_11'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_12'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_13'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_14'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_15'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_16'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_17'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_18'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_19'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_20'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_21'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_22'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_23'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_24'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_25'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_26'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_27'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_28'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_29'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_29') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_30'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_30') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_31'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_31') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_32'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_32') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_33'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_33') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_34'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_34') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_35'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_35') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_36'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_36') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_37'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_37') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_38'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_38') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_39'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_39') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_40'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_40') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_41'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_41') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_42'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_42') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_43'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_43') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_44'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_44') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_45'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_45') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_46'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_46') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_47'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_47') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_48'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_48') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_49'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_49') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_50'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_50') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_51'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_51') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_52'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_52') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_53'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_53') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_54'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_54') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_55'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_55') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_56'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_56') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_57'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_57') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_58'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_58') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_59'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_59') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_60'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_60') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_61'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_61') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_62'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_62') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_63'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_63') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_64'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_64') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_65'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_65') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_66'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_66') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_67'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_67') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_68'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_68') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_69'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_69') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_70'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_70') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_71'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_71') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_72'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_72') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_73'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_73') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_74'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_74') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_75'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_75') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_76'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_76') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_77'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_77') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_78'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_78') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_79'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_79') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_80'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_80') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_81'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_81') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_82'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_82') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_83'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_83') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_84'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_84') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_85'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_85') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_86'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_86') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_87'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_87') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_88'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_88') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_89'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_89') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_90'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_90') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_91'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_91') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_92'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_92') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_93'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_93') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_94'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_94') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_95'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_95') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_96'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_96') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_97'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_97') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_98'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_98') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_99'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_99') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_100'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_100') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_101'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_101') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_102'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_102') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_103'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_103') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_104'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_104') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_105'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_105') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_106'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_106') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_107'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_107') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_108'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_108') # type: ignore # mutmut generated
mutants_xǁCharacterǁto_portable_document__mutmut['xǁCharacterǁto_portable_document__mutmut_109'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁto_portable_document__mutmut_109') # type: ignore # mutmut generated

mutants_xǁCharacterǁfrom_portable_document__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_1'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_2'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_3'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_4'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_5'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_6'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_7'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_8'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_9'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_10'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_11'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_12'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_13'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_14'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_15'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_16'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_17'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_18'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_19'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_20'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_21'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_22'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_23'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_24'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_25'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_26'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_27'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_28'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_29'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_29') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_30'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_30') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_31'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_31') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_32'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_32') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_33'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_33') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_34'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_34') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_35'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_35') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_36'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_36') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_37'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_37') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_38'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_38') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_39'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_39') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_40'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_40') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_41'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_41') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_42'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_42') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_43'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_43') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_44'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_44') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_45'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_45') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_46'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_46') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_47'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_47') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_48'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_48') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_49'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_49') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_50'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_50') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_51'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_51') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_52'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_52') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_53'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_53') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_54'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_54') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_55'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_55') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_56'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_56') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_57'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_57') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_58'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_58') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_59'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_59') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_60'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_60') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_61'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_61') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_62'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_62') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_63'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_63') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_64'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_64') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_65'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_65') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_66'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_66') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_67'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_67') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_68'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_68') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_69'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_69') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_70'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_70') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_71'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_71') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_72'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_72') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_73'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_73') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_74'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_74') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_75'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_75') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_76'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_76') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_77'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_77') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_78'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_78') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_79'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_79') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_80'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_80') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_81'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_81') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_82'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_82') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_83'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_83') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_84'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_84') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_85'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_85') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_86'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_86') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_87'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_87') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_88'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_88') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_89'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_89') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_90'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_90') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_91'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_91') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_92'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_92') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_93'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_93') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_94'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_94') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_95'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_95') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_96'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_96') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_97'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_97') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_98'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_98') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_99'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_99') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_100'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_100') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_101'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_101') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_102'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_102') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_103'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_103') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_104'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_104') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_105'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_105') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_106'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_106') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_107'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_107') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_108'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_108') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_109'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_109') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_110'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_110') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_111'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_111') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_112'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_112') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_113'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_113') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_114'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_114') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_115'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_115') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_116'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_116') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_117'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_117') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_118'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_118') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_119'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_119') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_120'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_120') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_121'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_121') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_122'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_122') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_123'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_123') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_124'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_124') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_125'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_125') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_126'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_126') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_127'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_127') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_128'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_128') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_129'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_129') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_130'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_130') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_131'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_131') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_132'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_132') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_133'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_133') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_134'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_134') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_135'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_135') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_136'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_136') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_137'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_137') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_138'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_138') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_139'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_139') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_140'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_140') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_141'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_141') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_142'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_142') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_143'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_143') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_144'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_144') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_145'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_145') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_146'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_146') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_147'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_147') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_148'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_148') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_149'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_149') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_150'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_150') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_151'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_151') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_152'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_152') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_153'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_153') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_154'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_154') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_155'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_155') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_156'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_156') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_157'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_157') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_158'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_158') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_159'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_159') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_160'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_160') # type: ignore # mutmut generated
mutants_xǁCharacterǁfrom_portable_document__mutmut['xǁCharacterǁfrom_portable_document__mutmut_161'] = _mutmut_get_class_attribute(Character, 'xǁCharacterǁfrom_portable_document__mutmut_161') # type: ignore # mutmut generated
