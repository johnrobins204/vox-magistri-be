from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Literal
from uuid import uuid4

from pydantic import Field, field_validator, model_validator

from app.models.action_economy.actors import PersistentEconomyProfile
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

    def grant_temp_hp(self, amount: int) -> int:
        """Grant temporary HP using standard 5e/5.5e non-stacking rules (keep higher)."""
        if amount < 0:
            raise DomainInvariantError("temp HP amount must be non-negative")
        if amount > self.hit_points.temporary:
            self.hit_points.temporary = amount
            self.touch()
        return self.hit_points.temporary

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

    @classmethod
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
