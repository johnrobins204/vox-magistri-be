from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

from pydantic import ConfigDict, Field

from app.models.action_economy.resources import PersistentResourceState
from app.models.base import MutableDomainModel
from app.models.character.ability import AbilityScores
from app.models.character.proficiencies import CharacterProficiencies
from app.models.character.progression import CharacterProgression
from app.models.character.skills import CharacterSkills
from app.models.character.spellcasting import SpellcastingProfile

if TYPE_CHECKING:
    from app.models.character.character import Character
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class EconomyCombatStats(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    speed_walk: int = Field(default=30, ge=0)
    speed_fly: int = Field(default=0, ge=0)
    speed_swim: int = Field(default=0, ge=0)
    speed_climb: int = Field(default=0, ge=0)
    speed_burrow: int = Field(default=0, ge=0)
    armor_class: int = Field(default=10, ge=0, le=30)
    initiative_bonus: int = 0
    passive_perception: int = 10
    passive_investigation: int = 10
    passive_insight: int = 10


class PersistentEconomyProfile(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    combat_stats: EconomyCombatStats = Field(default_factory=EconomyCombatStats)
    resources: PersistentResourceState = Field(default_factory=PersistentResourceState)


class NPCProfile(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    abilities: AbilityScores = Field(default_factory=AbilityScores)
    progression: CharacterProgression = Field(default_factory=CharacterProgression)
    proficiencies: CharacterProficiencies = Field(default_factory=CharacterProficiencies)
    skills: CharacterSkills = Field(default_factory=CharacterSkills)
    spellcasting: SpellcastingProfile = Field(default_factory=SpellcastingProfile)
    combat_stats: EconomyCombatStats = Field(default_factory=EconomyCombatStats)
    resources: PersistentResourceState = Field(default_factory=PersistentResourceState)


@dataclass(frozen=True)
class ResolvedActor:
    """One participant-owned persistent mechanics source."""

    participant_id: str
    source: Character | NPCProfile
    kind: Literal["character", "npc_profile"]

    @property
    def character(self) -> Character | None:
        return self.source if self.kind == "character" else None  # type: ignore[return-value]

    @property
    def npc_profile(self) -> NPCProfile | None:
        return self.source if self.kind == "npc_profile" else None  # type: ignore[return-value]
