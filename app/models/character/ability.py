from typing import Literal

from pydantic import Field

from app.models.base import MutableDomainModel
from app.rules.abilities import ability_modifier

AbilityName = Literal[
    "strength",
    "dexterity",
    "constitution",
    "intelligence",
    "wisdom",
    "charisma",
]

ABILITY_NAMES: tuple[AbilityName, ...] = (
    "strength",
    "dexterity",
    "constitution",
    "intelligence",
    "wisdom",
    "charisma",
)


class AbilityScores(MutableDomainModel):
    """The six mutable ability scores for a character."""

    strength: int = Field(default=10, ge=0, le=30)
    dexterity: int = Field(default=10, ge=0, le=30)
    constitution: int = Field(default=10, ge=0, le=30)
    intelligence: int = Field(default=10, ge=0, le=30)
    wisdom: int = Field(default=10, ge=0, le=30)
    charisma: int = Field(default=10, ge=0, le=30)

    def score(self, ability: AbilityName) -> int:
        return getattr(self, ability)

    def modifier(self, ability: AbilityName) -> int:
        return ability_modifier(self.score(ability))

    def all_modifiers(self) -> dict[AbilityName, int]:
        return {ability: self.modifier(ability) for ability in ABILITY_NAMES}
