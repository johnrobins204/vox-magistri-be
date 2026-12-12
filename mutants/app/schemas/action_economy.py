from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class _ClosedStep(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ruleset: Literal["5.5e"] = "5.5e"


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
    target_ids: list[str] = Field(default_factory=list, max_length=20)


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

    @model_validator(mode="after")
    def validate_plan_identity_and_end_turn(self) -> ActionEconomyPlan:
        if any(step.ruleset != self.ruleset for step in self.steps):
            raise ValueError("mixed or mismatched ruleset")
        end_turn_count = sum(isinstance(step, EndTurnStep) for step in self.steps)
        if end_turn_count > 1:
            raise ValueError("duplicate end-turn step")
        return self


def adapt_draft_plan(value: Any) -> ActionEconomyPlan:
    """Project a serialized draft plan into kind-specific mechanics fields."""
    if hasattr(value, "model_dump"):
        value = value.model_dump(mode="json")
    if not isinstance(value, dict):
        raise ValueError("draft plan must be a dictionary")
    fields_by_kind = {
        "move": {"kind", "ruleset", "distance_feet"},
        "action": {"kind", "ruleset", "action_id"},
        "bonus": {"kind", "ruleset", "action_id"},
        "reaction": {"kind", "ruleset", "action_id"},
        "check": {"kind", "ruleset", "ability", "skill", "dc"},
        "save": {"kind", "ruleset", "ability", "dc"},
        "cast": {"kind", "ruleset", "spell_id", "target_ids"},
        "resource": {"kind", "ruleset", "resource_id"},
        "end-turn": {"kind", "ruleset"},
    }
    projected = []
    for raw in value.get("steps") or []:
        if hasattr(raw, "model_dump"):
            raw = raw.model_dump(mode="json")
        if not isinstance(raw, dict):
            raise ValueError("draft plan step must be a dictionary")
        kind = raw.get("kind")
        allowed = fields_by_kind.get(kind)
        if allowed is None:
            raise ValueError(f"unknown draft plan step kind: {kind}")
        projected.append({key: raw[key] for key in allowed if key in raw})
    return ActionEconomyPlan.model_validate(
        {
            "actor_id": value.get("actor_id") or "player",
            "ruleset": value.get("ruleset") or "5.5e",
            "steps": projected,
        }
    )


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
    "adapt_draft_plan",
]
