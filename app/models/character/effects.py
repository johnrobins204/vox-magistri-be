from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import Field

from app.models.base import MutableDomainModel, new_domain_id


class ConditionName(str, Enum):
    BLINDED = "blinded"
    CHARMED = "charmed"
    DEAFENED = "deafened"
    FRIGHTENED = "frightened"
    GRAPPLED = "grappled"
    INCAPACITATED = "incapacitated"
    INVISIBLE = "invisible"
    PARALYZED = "paralyzed"
    PETRIFIED = "petrified"
    POISONED = "poisoned"
    PRONE = "prone"
    RESTRAINED = "restrained"
    STUNNED = "stunned"
    UNCONSCIOUS = "unconscious"


EffectTarget = Literal[
    "ac",
    "attack_rolls",
    "saving_throws",
    "ability_checks",
    "speed",
    "damage",
    "custom",
]


class ActiveEffect(MutableDomainModel):
    """A temporary or ongoing buff, debuff, spell effect, or curse."""

    id: str = Field(default_factory=lambda: new_domain_id("eff"))
    name: str = Field(min_length=1)
    source: str = ""
    target: EffectTarget = "custom"
    flat_modifier: int = 0
    dice_modifier: str = ""
    rounds_remaining: int | None = Field(default=None, ge=0)
    requires_concentration: bool = False
    notes: str = ""


class CharacterEffects(MutableDomainModel):
    """Tracks active 5e conditions, exhaustion, and timed effects."""

    conditions: set[ConditionName] = Field(default_factory=set)
    exhaustion_level: int = Field(default=0, ge=0, le=6)
    active_effects: list[ActiveEffect] = Field(default_factory=list)

    def add_condition(self, condition: ConditionName) -> None:
        self.conditions.add(condition)

    def remove_condition(self, condition: ConditionName) -> None:
        self.conditions.discard(condition)

    def has_condition(self, condition: ConditionName) -> bool:
        return condition in self.conditions

    def set_concentration_effect(self, effect: ActiveEffect) -> None:
        """Enforce single-concentration rule by replacing any prior concentration effect."""
        effect.requires_concentration = True
        self.clear_concentration()
        self.active_effects.append(effect)

    def clear_concentration(self) -> None:
        self.active_effects = [
            eff for eff in self.active_effects if not eff.requires_concentration
        ]

    def total_flat_modifier(self, target: EffectTarget) -> int:
        return sum(
            eff.flat_modifier for eff in self.active_effects if eff.target == target
        )

    def tick_round(self) -> list[ActiveEffect]:
        """Decrement round timers by 1 and remove expired effects."""
        still_active: list[ActiveEffect] = []
        expired: list[ActiveEffect] = []
        for eff in self.active_effects:
            if eff.rounds_remaining is None:
                still_active.append(eff)
            elif eff.rounds_remaining <= 1:
                expired.append(eff)
            else:
                eff.rounds_remaining -= 1
                still_active.append(eff)
        self.active_effects = still_active
        return expired
