from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Literal
from uuid import uuid4

from pydantic import Field, field_validator, model_validator

from app.models.action_economy import PersistentEconomyProfile
from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.conditions import normalize_conditions
from app.models.inventory.containers import InventoryLedger
from app.models.inventory.mounts_veh import MountOrVehicle
from app.models.inventory.stronghold_assets import StrongholdAsset
from app.models.inventory.treasure import Treasure

AbilityName = Literal["STR", "DEX", "CON", "INT", "WIS", "CHA"]
ABILITY_ORDER: tuple[AbilityName, ...] = ("STR", "DEX", "CON", "INT", "WIS", "CHA")


def ability_modifier(score: int) -> int:
    """Standard 5e/5.5e ability modifier: floor((score - 10) / 2)."""
    return (score - 10) // 2


class AbilityScores(MutableDomainModel):
    STR: int = Field(default=10, ge=1, le=30)
    DEX: int = Field(default=10, ge=1, le=30)
    CON: int = Field(default=10, ge=1, le=30)
    INT: int = Field(default=10, ge=1, le=30)
    WIS: int = Field(default=10, ge=1, le=30)
    CHA: int = Field(default=10, ge=1, le=30)

    def modifier(self, ability: AbilityName) -> int:
        return ability_modifier(getattr(self, ability))

    def all_modifiers(self) -> dict[AbilityName, int]:
        return {key: ability_modifier(getattr(self, key)) for key in ABILITY_ORDER}


class CharacterIdentity(MutableDomainModel):
    name: str
    lineage: str = ""
    species_id: str | None = None
    subrace_id: str | None = None
    age: int | None = None
    gender: str | None = None
    height: str | None = None
    weight: str | None = None
    alignment: str | None = None
    background_id: str | None = None
    faith: str | None = None
    homeland: str | None = None
    appearance: str = ""
    personality_traits: list[str] = Field(default_factory=list)
    ideals: list[str] = Field(default_factory=list)
    bonds: list[str] = Field(default_factory=list)
    flaws: list[str] = Field(default_factory=list)
    notes: str = ""


class AbilitySaveState(MutableDomainModel):
    strength: bool = False
    dexterity: bool = False
    constitution: bool = False
    intelligence: bool = False
    wisdom: bool = False
    charisma: bool = False


class SkillState(MutableDomainModel):
    proficient: bool = False
    expertise: bool = False


class Skills(MutableDomainModel):
    athletics: SkillState = Field(default_factory=SkillState)
    acrobatics: SkillState = Field(default_factory=SkillState)
    sleight_of_hand: SkillState = Field(default_factory=SkillState)
    stealth: SkillState = Field(default_factory=SkillState)
    arcana: SkillState = Field(default_factory=SkillState)
    history: SkillState = Field(default_factory=SkillState)
    investigation: SkillState = Field(default_factory=SkillState)
    nature: SkillState = Field(default_factory=SkillState)
    religion: SkillState = Field(default_factory=SkillState)
    animal_handling: SkillState = Field(default_factory=SkillState)
    insight: SkillState = Field(default_factory=SkillState)
    medicine: SkillState = Field(default_factory=SkillState)
    perception: SkillState = Field(default_factory=SkillState)
    survival: SkillState = Field(default_factory=SkillState)
    deception: SkillState = Field(default_factory=SkillState)
    intimidation: SkillState = Field(default_factory=SkillState)
    performance: SkillState = Field(default_factory=SkillState)
    persuasion: SkillState = Field(default_factory=SkillState)


class ClassLevel(MutableDomainModel):
    class_id: str
    subclass_id: str | None = None
    level: int = Field(default=1, ge=1, le=20)


class CharacterClasses(MutableDomainModel):
    classes: list[ClassLevel] = Field(default_factory=list)


class HitPoints(MutableDomainModel):
    current: int = Field(ge=0, le=999)
    maximum: int = Field(ge=1, le=999)
    temporary: int = Field(default=0, ge=0, le=999)
    hit_dice_current: dict[str, int] = Field(default_factory=dict)
    hit_dice_max: dict[str, int] = Field(default_factory=dict)
    death_successes: int = Field(default=0, ge=0, le=3)
    death_failures: int = Field(default=0, ge=0, le=3)


class CombatStats(MutableDomainModel):
    armor_class: int = Field(default=10, ge=0, le=30)
    initiative_bonus: int = 0
    speed_walk: int = Field(default=30, ge=0)
    speed_fly: int = Field(default=0, ge=0)
    speed_swim: int = Field(default=0, ge=0)
    speed_climb: int = Field(default=0, ge=0)
    speed_burrow: int = Field(default=0, ge=0)
    passive_perception: int = 10
    passive_investigation: int = 10
    passive_insight: int = 10


class Resource(MutableDomainModel):
    name: str
    current: int = Field(ge=0)
    maximum: int = Field(ge=0)


class ResourcePool(MutableDomainModel):
    resources: list[Resource] = Field(default_factory=list)


class SpellSlots(MutableDomainModel):
    level_1: int = Field(default=0, ge=0)
    level_2: int = Field(default=0, ge=0)
    level_3: int = Field(default=0, ge=0)
    level_4: int = Field(default=0, ge=0)
    level_5: int = Field(default=0, ge=0)
    level_6: int = Field(default=0, ge=0)
    level_7: int = Field(default=0, ge=0)
    level_8: int = Field(default=0, ge=0)
    level_9: int = Field(default=0, ge=0)


class Spellcasting(MutableDomainModel):
    casting_ability: AbilityName | None = None
    spell_attack_bonus: int = 0
    spell_save_dc: int = 8
    slots_current: SpellSlots = Field(default_factory=SpellSlots)
    slots_max: SpellSlots = Field(default_factory=SpellSlots)
    prepared_spells: list[str] = Field(default_factory=list)
    known_spells: list[str] = Field(default_factory=list)


class Proficiencies(MutableDomainModel):
    armor: list[str] = Field(default_factory=list)
    weapons: list[str] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)


class Defenses(MutableDomainModel):
    resistances: list[str] = Field(default_factory=list)
    immunities: list[str] = Field(default_factory=list)
    vulnerabilities: list[str] = Field(default_factory=list)
    condition_immunities: list[str] = Field(default_factory=list)


class CharacterFeature(MutableDomainModel):
    id: str
    source: str
    name: str
    description: str
    uses_current: int | None = None
    uses_max: int | None = None


class Character(MutableDomainModel):
    """Mutable runtime character domain model aligned with ADR-0008 and ADR-0018."""

    id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=64)
    name: str = Field(..., min_length=1, max_length=60)
    lineage: str = Field(default="", max_length=60)
    species_id: str | None = Field(default=None, max_length=64, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    char_class: str = Field(default="", max_length=40)
    level: int = Field(default=1, ge=1, le=20)
    hp_current: int = Field(default=10, ge=0, le=999)
    hp_max: int = Field(default=10, ge=1, le=999)
    temp_hp: int = Field(default=0, ge=0, le=999)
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
    spellcasting: Any = Field(default_factory=dict)
    progression: Any = Field(default_factory=dict)
    proficiencies: Any = Field(default_factory=dict)
    skills: Any = Field(default_factory=dict)

    @field_validator("conditions", mode="before")
    @classmethod
    def _clean_conditions(cls, value: Any) -> list[str]:
        return normalize_conditions(value)

    @model_validator(mode="after")
    def _clamp_hp(self) -> Character:
        if self.hp_current > self.hp_max:
            self.hp_current = self.hp_max
        return self

    @property
    def proficiency_bonus(self) -> int:
        return 2 + (self.level - 1) // 4

    def grant_temp_hp(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.temp_hp:
            self.temp_hp = amount
            self.touch()
        return self.temp_hp

    def take_damage(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("damage amount must be non-negative")
        if amount == 0:
            return 0
        remaining = amount
        if self.temp_hp > 0:
            absorbed = min(self.temp_hp, remaining)
            self.temp_hp -= absorbed
            remaining -= absorbed
        before = self.hp_current
        self.hp_current = max(0, self.hp_current - remaining)
        self.touch()
        return before - self.hp_current

    def heal(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError("heal amount must be non-negative")
        before = self.hp_current
        self.hp_current = min(self.hp_max, self.hp_current + amount)
        self.touch()
        return self.hp_current - before

    def add_condition(self, condition: str) -> None:
        text = condition.strip()[:40].strip()
        if not text:
            return
        if any(c.casefold() == text.casefold() for c in self.conditions):
            return
        self.conditions = [*self.conditions, text]
        self.touch()

    def remove_condition(self, condition: str) -> bool:
        target = condition.strip().casefold()
        kept = [c for c in self.conditions if c.casefold() != target]
        if len(kept) == len(self.conditions):
            return False
        self.conditions = kept
        self.touch()
        return True

    def reconcile_progression(self, class_slug: str, total_level: int) -> None:
        """Set the compact class/level fields to match CharacterProgression."""
        if not class_slug.strip():
            raise DomainInvariantError("Progression class identifier is required")
        if total_level < 1 or total_level > 20:
            raise DomainInvariantError("Character total level must be between 1 and 20")
        self.char_class = class_slug
        self.level = total_level
        self.touch()

    def to_session_payload(self) -> dict[str, Any]:
        return self.model_dump(mode="json")

    @classmethod
    def from_session_payload(cls, raw: dict[str, Any]) -> Character:
        return cls.model_validate(raw)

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
                "name": self.name,
                "lineage": self.lineage,
                "speciesId": self.species_id,
                "charClass": self.char_class,
                "level": self.level,
                "hpCurrent": self.hp_current,
                "hpMax": self.hp_max,
                "tempHp": self.temp_hp,
                "ac": self.ac,
                "abilities": self.abilities.model_dump(),
                "conditions": list(self.conditions),
                "treasure": self.treasure.model_dump(mode="json"),
                "notes": self.notes,
            },
        }
        if extensions:
            doc["extensions"] = dict(extensions)
        return doc

    @classmethod
    def from_portable_document(cls, doc: dict[str, Any]) -> Character:
        if doc.get("format") != "vox-character":
            raise DomainInvariantError("Unsupported character document format")
        if doc.get("formatVersion") != 1:
            raise DomainInvariantError(
                f"Unsupported character document version: {doc.get('formatVersion')}"
            )
        raw = doc.get("character")
        if not isinstance(raw, dict):
            raise DomainInvariantError("Missing character payload in portable document")
        return cls.model_validate(
            {
                "id": raw["id"],
                "name": raw["name"],
                "lineage": raw.get("lineage", ""),
                "species_id": raw.get("speciesId"),
                "char_class": raw.get("charClass", ""),
                "level": raw.get("level", 1),
                "hp_current": raw.get("hpCurrent", 10),
                "hp_max": raw.get("hpMax", 10),
                "temp_hp": raw.get("tempHp", 0),
                "ac": raw.get("ac", 10),
                "abilities": raw.get("abilities", {}),
                "conditions": raw.get("conditions", []),
                "treasure": raw.get("treasure", {}),
                "notes": raw.get("notes", ""),
            }
        )
