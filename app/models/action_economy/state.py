from __future__ import annotations

from typing import Literal, Self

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


class PlanProgress(MutableDomainModel):
    model_config = ConfigDict(extra="forbid")

    total_steps: int = Field(default=0, ge=0)
    completed_steps: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _validate_progress(self) -> Self:
        if self.completed_steps > self.total_steps:
            raise ValueError("completed plan steps cannot exceed total steps")
        return self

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
