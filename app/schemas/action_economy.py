from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_serializer, model_validator


class _ClosedStep(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, frozen=True)

    ruleset: Literal["5.5e"] = "5.5e"
    tool: str | None = Field(default=None, min_length=1, max_length=64)
    args: str | None = Field(default=None, max_length=200)
    target_id: str | None = Field(default=None, min_length=1, max_length=64)
    target_ids: list[str] = Field(default_factory=list, max_length=20)


class MoveStep(_ClosedStep):
    kind: Literal["move"] = "move"
    distance_feet: int = Field(..., ge=0, le=300)


class ActionStep(_ClosedStep):
    kind: Literal["action"] = "action"
    action_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class BonusStep(_ClosedStep):
    kind: Literal["bonus"] = "bonus"
    action_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class ReactionStep(_ClosedStep):
    kind: Literal["reaction"] = "reaction"
    action_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class CheckStep(_ClosedStep):
    kind: Literal["check"] = "check"
    ability: Literal["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"]
    skill: str | None = Field(default=None, min_length=1, max_length=40)
    dc: int = Field(..., ge=1, le=30)


class SaveStep(_ClosedStep):
    kind: Literal["save"] = "save"
    ability: Literal["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"]
    dc: int = Field(..., ge=1, le=30)


class CastStep(_ClosedStep):
    kind: Literal["cast"] = "cast"
    spell_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class ResourceStep(_ClosedStep):
    kind: Literal["resource"] = "resource"
    resource_id: str = Field(
        ..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    )


class EndTurnStep(_ClosedStep):
    kind: Literal["end-turn"] = "end-turn"


PlanStep = Annotated[
    MoveStep
    | ActionStep
    | BonusStep
    | ReactionStep
    | CheckStep
    | SaveStep
    | CastStep
    | ResourceStep
    | EndTurnStep,
    Field(discriminator="kind"),
]


class ActionEconomyPlan(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    actor_id: str = Field(..., min_length=1, max_length=64)
    ruleset: Literal["5.5e"] = "5.5e"
    steps: list[PlanStep] = Field(..., min_length=1, max_length=20)

    @field_serializer("steps")
    def serialize_mechanics_steps(self, steps: Any) -> list[dict[str, Any]]:
        serialized: list[dict[str, Any]] = []
        for step in steps:
            data = step.model_dump(mode="json")
            data.pop("tool", None)
            data.pop("args", None)
            data.pop("target_id", None)
            if not isinstance(step, CastStep):
                data.pop("target_ids", None)
            serialized.append(data)
        return serialized

    @model_validator(mode="after")
    def validate_plan_identity_and_end_turn(self) -> ActionEconomyPlan:
        if any(step.ruleset != self.ruleset for step in self.steps):
            raise ValueError("mixed or mismatched ruleset")
        end_turn_count = sum(isinstance(step, EndTurnStep) for step in self.steps)
        if end_turn_count > 1:
            raise ValueError("duplicate end-turn step")
        return self


__all__ = [
    "ActionEconomyPlan",
    "ActionStep",
    "BonusStep",
    "CastStep",
    "CheckStep",
    "EndTurnStep",
    "MoveStep",
    "PlanStep",
    "ReactionStep",
    "ResourceStep",
    "SaveStep",
]
