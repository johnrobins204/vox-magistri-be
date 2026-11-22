from __future__ import annotations

import math
from typing import Literal

from pydantic import Field

from app.models.base import MutableDomainModel

AbilityName = Literal["str", "dex", "con", "int", "wis", "cha"]
ABILITY_NAMES: tuple[AbilityName, ...] = ("str", "dex", "con", "int", "wis", "cha")


def compute_ability_modifier(score: int) -> int:
    """Standard 5e ability modifier: floor((score - 10) / 2)."""
    return math.floor((score - 10) / 2)


class AbilityScores(MutableDomainModel):
    """Mutable six-ability score block."""

    str: int = Field(default=10, ge=1, le=30)
    dex: int = Field(default=10, ge=1, le=30)
    con: int = Field(default=10, ge=1, le=30)
    int: int = Field(default=10, ge=1, le=30)
    wis: int = Field(default=10, ge=1, le=30)
    cha: int = Field(default=10, ge=1, le=30)

    def score(self, ability: AbilityName) -> int:
        return int(getattr(self, ability))

    def modifier(self, ability: AbilityName) -> int:
        return compute_ability_modifier(self.score(ability))

    def all_modifiers(self) -> dict[AbilityName, int]:
        return {ab: self.modifier(ab) for ab in ABILITY_NAMES}


class CharacterIdentity(MutableDomainModel):
    """Biographical, lineage, background, and narrative roleplay traits."""

    species_slug: str = ""
    subspecies_slug: str = ""
    background_slug: str = ""
    alignment: str = ""
    pronouns: str = ""
    age: str = ""
    height: str = ""
    weight: str = ""
    eyes: str = ""
    skin: str = ""
    hair: str = ""
    appearance: str = ""
    personality_traits: list[str] = Field(default_factory=list)
    ideals: list[str] = Field(default_factory=list)
    bonds: list[str] = Field(default_factory=list)
    flaws: list[str] = Field(default_factory=list)
    backstory: str = ""
