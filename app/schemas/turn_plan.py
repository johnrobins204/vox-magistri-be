from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schemas.turn import TurnDraftPlan


class TurnPlanLookup(BaseModel):
    """A bounded, read-only marker for an approved /rules lookup."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    tool: str = Field(default="rules", frozen=True)
    query: str = Field(..., min_length=1, max_length=200)
    text: str = Field(default="", max_length=2000)
    rule_ids: list[str] = Field(default_factory=list, max_length=20)


class TurnPlanProposal(BaseModel):
    """One strict child-intent planning result."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    explanation: str = Field(..., min_length=1, max_length=500)
    plan: TurnDraftPlan | None = None
    retryable: bool = False
    lookup: TurnPlanLookup | None = None

    @model_validator(mode="after")
    def validate_resolved_shape(self) -> TurnPlanProposal:
        if self.plan is None and not self.retryable:
            raise ValueError("an unresolved plan must be retryable")
        if self.plan is not None and self.retryable:
            raise ValueError("a resolved plan cannot be retryable")
        if self.plan is not None and not self.plan.steps:
            raise ValueError("a resolved plan must contain at least one step")
        return self

    @property
    def lookup_used(self) -> bool:
        return self.lookup is not None

    @property
    def lookup_markers(self) -> list[TurnPlanLookup]:
        return [self.lookup] if self.lookup is not None else []


TurnPlanLookupMarker = TurnPlanLookup


__all__ = [
    "TurnPlanLookup",
    "TurnPlanLookupMarker",
    "TurnPlanProposal",
]
