from __future__ import annotations

from typing import Any, Literal, Self

from pydantic import ConfigDict, Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel

Ruleset = Literal["5.5e"]


class MovementState(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    walk_remaining: int = Field(default=0, ge=0)
    fly_remaining: int = Field(default=0, ge=0)
    swim_remaining: int = Field(default=0, ge=0)
    climb_remaining: int = Field(default=0, ge=0)
    burrow_remaining: int = Field(default=0, ge=0)

    @model_validator(mode="before")
    @classmethod
    def _accept_mode_names(cls, value: object) -> object:
        if not isinstance(value, dict):
            return value
        data = dict(value)
        for mode in ("walk", "fly", "swim", "climb", "burrow"):
            if mode in data:
                data[f"{mode}_remaining"] = data.pop(mode)
        return data

    @property
    def walk(self) -> int:
        return self.walk_remaining

    @property
    def fly(self) -> int:
        return self.fly_remaining

    @property
    def swim(self) -> int:
        return self.swim_remaining

    @property
    def climb(self) -> int:
        return self.climb_remaining

    @property
    def burrow(self) -> int:
        return self.burrow_remaining

    @property
    def total_remaining(self) -> int:
        return (
            self.walk_remaining
            + self.fly_remaining
            + self.swim_remaining
            + self.climb_remaining
            + self.burrow_remaining
        )


class FiniteActionEconomy(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    action_remaining: int = Field(default=1, ge=0, le=1)
    bonus_remaining: int = Field(default=1, ge=0, le=1)
    reaction_remaining: int = Field(default=1, ge=0, le=1)

    @model_validator(mode="before")
    @classmethod
    def _accept_counts(cls, value: object) -> object:
        if not isinstance(value, dict):
            return value
        data = dict(value)
        for kind in ("action", "bonus", "reaction"):
            if kind in data:
                data[f"{kind}_remaining"] = data.pop(kind)
        return data

    @property
    def action(self) -> int:
        return self.action_remaining

    @property
    def bonus(self) -> int:
        return self.bonus_remaining

    @property
    def reaction(self) -> int:
        return self.reaction_remaining


class PlanProgress(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    total_steps: int = Field(default=0, ge=0)
    completed_steps: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _validate_progress(self) -> Self:
        if self.completed_steps > self.total_steps:
            raise ValueError("completed plan steps cannot exceed total steps")
        return self

    @property
    def completed(self) -> int:
        return self.completed_steps

    @property
    def remaining(self) -> int:
        return self.total_steps - self.completed_steps

    def complete_next(self) -> None:
        if self.completed_steps >= self.total_steps:
            raise DomainInvariantError("plan has no remaining steps")
        self.completed_steps += 1


class ParticipantEconomyState(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    participant_id: str = Field(min_length=1, max_length=64)
    ruleset: Ruleset = "5.5e"
    movement: MovementState = Field(default_factory=MovementState)
    finite: FiniteActionEconomy = Field(default_factory=FiniteActionEconomy)
    plan: PlanProgress = Field(default_factory=PlanProgress)

    @property
    def action_economy(self) -> FiniteActionEconomy:
        return self.finite

    @property
    def plan_progress(self) -> PlanProgress:
        return self.plan

    @property
    def action_remaining(self) -> int:
        return self.finite.action_remaining

    @property
    def bonus_remaining(self) -> int:
        return self.finite.bonus_remaining

    @property
    def reaction_remaining(self) -> int:
        return self.finite.reaction_remaining

    @property
    def walk_remaining(self) -> int:
        return self.movement.walk_remaining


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

    spellcasting: dict[str, Any] = Field(default_factory=dict)
    features: dict[str, Any] = Field(default_factory=dict)
    proficiencies: dict[str, Any] = Field(default_factory=dict)
    checks_and_saves: dict[str, Any] = Field(default_factory=dict)
    combat_stats: EconomyCombatStats = Field(default_factory=EconomyCombatStats)
    inventory_charges: dict[str, int] = Field(default_factory=dict)


class NPCProfile(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    spellcasting: dict[str, Any] = Field(default_factory=dict)
    features: dict[str, Any] = Field(default_factory=dict)
    proficiencies: dict[str, Any] = Field(default_factory=dict)
    checks_and_saves: dict[str, Any] = Field(default_factory=dict)
    combat_stats: EconomyCombatStats = Field(default_factory=EconomyCombatStats)
    inventory_charges: dict[str, int] = Field(default_factory=dict)


# Backward-readable names for callers that use the shorter model vocabulary.
FiniteActionState = FiniteActionEconomy
ActorEconomyState = ParticipantEconomyState
CharacterEconomyProfile = PersistentEconomyProfile
NPCResourceProfile = NPCProfile
CombatStats = EconomyCombatStats

__all__ = [
    "ActorEconomyState",
    "CharacterEconomyProfile",
    "CombatStats",
    "EconomyCombatStats",
    "FiniteActionEconomy",
    "FiniteActionState",
    "MovementState",
    "NPCProfile",
    "NPCResourceProfile",
    "ParticipantEconomyState",
    "PersistentEconomyProfile",
    "PlanProgress",
    "Ruleset",
]
