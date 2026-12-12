from __future__ import annotations

from datetime import datetime
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

from app.schemas.action_economy import ActionEconomyPlan
from app.services.messages import MAX_INPUT_CHARS

PreservedPrompt = Annotated[str, StringConstraints(strip_whitespace=False)]


class _ClosedDraftStep(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, frozen=True)

    ruleset: Literal["5.5e"] = "5.5e"
    tool: str | None = Field(default=None, min_length=1, max_length=64)
    args: str | None = Field(default=None, max_length=200)
    target_id: str | None = Field(default=None, min_length=1, max_length=64)
    target_ids: list[str] = Field(default_factory=list, max_length=20)


class DraftMoveStep(_ClosedDraftStep):
    kind: Literal["move"] = "move"
    distance_feet: int = Field(..., ge=0, le=300)


class DraftActionStep(_ClosedDraftStep):
    kind: Literal["action"] = "action"
    action_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class DraftBonusStep(_ClosedDraftStep):
    kind: Literal["bonus"] = "bonus"
    action_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class DraftReactionStep(_ClosedDraftStep):
    kind: Literal["reaction"] = "reaction"
    action_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class DraftCheckStep(_ClosedDraftStep):
    kind: Literal["check"] = "check"
    ability: Literal["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"]
    skill: str | None = Field(default=None, min_length=1, max_length=40)
    dc: int = Field(..., ge=1, le=30)


class DraftSaveStep(_ClosedDraftStep):
    kind: Literal["save"] = "save"
    ability: Literal["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"]
    dc: int = Field(..., ge=1, le=30)


class DraftCastStep(_ClosedDraftStep):
    kind: Literal["cast"] = "cast"
    spell_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    target_ids: list[str] = Field(default_factory=list, max_length=20)


class DraftResourceStep(_ClosedDraftStep):
    kind: Literal["resource"] = "resource"
    resource_id: str = Field(
        ..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    )


class DraftEndTurnStep(_ClosedDraftStep):
    kind: Literal["end-turn"] = "end-turn"


DraftPlanStep = Annotated[
    DraftMoveStep
    | DraftActionStep
    | DraftBonusStep
    | DraftReactionStep
    | DraftCheckStep
    | DraftSaveStep
    | DraftCastStep
    | DraftResourceStep
    | DraftEndTurnStep,
    Field(discriminator="kind"),
]


class TurnDraftPlan(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, frozen=True)

    actor_id: str = Field(default="player", min_length=1, max_length=64)
    ruleset: Literal["5.5e"] = "5.5e"
    steps: list[DraftPlanStep] = Field(default_factory=list, max_length=20)

    @model_validator(mode="after")
    def validate_plan_rules(self) -> TurnDraftPlan:
        if any(step.ruleset != self.ruleset for step in self.steps):
            raise ValueError("mixed or mismatched ruleset")
        if sum(isinstance(step, DraftEndTurnStep) for step in self.steps) > 1:
            raise ValueError("duplicate end-turn step")
        return self


class TurnDraftIdentity(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    draft_id: str
    session_id: str


class TurnDraftValidation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    valid: bool
    errors: list[str] = Field(default_factory=list)
    guidance: list[str] = Field(default_factory=list)


class TurnDraft(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    draft_id: str
    session_id: str
    revision: int = Field(..., ge=1)
    lifecycle: Literal["active", "canceled", "committed"] = "active"
    prompt: str = Field(default="", max_length=MAX_INPUT_CHARS)
    plan: TurnDraftPlan = Field(default_factory=TurnDraftPlan)
    validation: TurnDraftValidation = Field(default_factory=lambda: TurnDraftValidation(valid=True))

    def __getitem__(self, key: str) -> Any:
        return getattr(self, key)


class TurnDraftStartReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    session_id: str = Field(..., min_length=1)
    prompt: PreservedPrompt = Field(default="", max_length=MAX_INPUT_CHARS)
    plan: TurnDraftPlan | None = None


class TurnDraftResumeReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    session_id: str = Field(..., min_length=1)
    draft_id: str | None = None


class TurnDraftUpdateReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)
    prompt: PreservedPrompt | None = Field(default=None, max_length=MAX_INPUT_CHARS)
    plan: TurnDraftPlan | None = None


class TurnDraftPreviewReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class TurnDraftCancelReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class TurnDraftRestartReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    session_id: str = Field(..., min_length=1)
    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class TurnDraftCommitReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class StartTurnAction(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: Literal["start_turn"] = "start_turn"
    prompt: PreservedPrompt = Field(default="", max_length=MAX_INPUT_CHARS)
    plan: TurnDraftPlan | None = None


class UpdateDraftAction(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: Literal["update_draft"] = "update_draft"
    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)
    prompt: PreservedPrompt | None = Field(default=None, max_length=MAX_INPUT_CHARS)
    plan: TurnDraftPlan | None = None


class PreviewDraftAction(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: Literal["preview_draft"] = "preview_draft"
    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class CancelTurnAction(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: Literal["cancel_turn"] = "cancel_turn"
    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class RestartTurnAction(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: Literal["restart_turn"] = "restart_turn"
    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


class CommitTurnAction(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    action: Literal["commit_turn"] = "commit_turn"
    draft_id: str = Field(..., min_length=1)
    revision: int = Field(..., ge=1)


TurnWorkflowAction = Annotated[
    StartTurnAction
    | UpdateDraftAction
    | PreviewDraftAction
    | CancelTurnAction
    | RestartTurnAction
    | CommitTurnAction,
    Field(discriminator="action"),
]


class TurnDraftConflict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    code: Literal["draft_not_found", "stale_revision", "draft_not_active"] = "stale_revision"
    draft_id: str
    revision: int | None = None
    current_revision: int | None = None


class TurnDraftPreviewResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    draft: TurnDraft
    validation: TurnDraftValidation
    guidance: list[str] = Field(default_factory=list)
    samples: list[dict[str, Any]] = Field(default_factory=list)


class TurnDraftOperationResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["started", "resumed", "updated", "canceled", "restarted", "authorized"]
    draft: TurnDraft


class CommittedTurnResp(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True)

    id: str
    session_id: str
    draft_id: str
    revision: int
    identity: str
    turn: dict[str, Any]
    committed_at: datetime


class TurnResolution(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    turn_id: str
    receipt_id: str
    draft_id: str
    revision: int
    turn_identity: str
    receipt_identity: str
    prompt: str
    plan: dict[str, Any] = Field(default_factory=dict)
    normalized_plan: dict[str, Any] = Field(default_factory=dict)
    outcomes: list[dict[str, Any]] = Field(default_factory=list)
    tool_results: list[dict[str, Any]] = Field(default_factory=list)
    committed_effects: list[dict[str, Any]] = Field(default_factory=list)
    character: dict[str, Any] | None = None
    encounter: dict[str, Any] | None = None
    economy: dict[str, Any] | None = None
    audit: dict[str, Any] | None = None


class TurnReceipt(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    identity: str
    turn_identity: str
    message_id: str | None = None
    final_intent_message_id: str | None = None
    evidence: dict[str, Any] | None = None


class TurnCommitResultResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["success", "display_failed"]
    committed: Literal[True] = True
    committed_turn: CommittedTurnResp
    receipt: TurnReceipt | None = None
    receipt_identity: str | None = None
    action_result: dict[str, Any] | None = None
    action_evidence: list[dict[str, Any]] = Field(default_factory=list)
    outcomes: list[dict[str, Any]] = Field(default_factory=list)
    narration: dict[str, Any] | None = None
    advanced: bool = False
    encounter: dict[str, Any] | None = None
    remaining_encounter: dict[str, Any] | None = None
    declaration_message_id: str | None = None
    reply_message_id: str | None = None
    display_error: str | None = None
    retryable: bool = False
    completed_ids: list[str] = Field(default_factory=list)
    rejected_ids: list[str] = Field(default_factory=list)


class TurnActionReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    tool: Literal["roll", "attack"] | None = None
    args: str | None = Field(default=None, max_length=200)
    target_id: str | None = None
    plan: ActionEconomyPlan | None = None

    @model_validator(mode="after")
    def validate_action_variant(self) -> TurnActionReq:
        if self.plan is not None:
            if self.tool is not None or self.args is not None or self.target_id is not None:
                raise ValueError("plan is mutually exclusive with legacy tool fields")
            return self
        if self.tool is None:
            raise ValueError("tool or plan is required")
        if self.args is None:
            raise ValueError("args is required")
        if not self.args.strip():
            raise ValueError("args is required")
        return self


class TurnDeclarationReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    kind: Literal["action", "dialogue", "combination"]
    dialogue_text: str | None = Field(default=None, max_length=MAX_INPUT_CHARS)
    action: TurnActionReq | None = None

    @model_validator(mode="after")
    def validate_declaration_shape(self) -> TurnDeclarationReq:
        if self.kind == "action":
            if self.action is None:
                raise ValueError("action is required")
            if self.dialogue_text is not None:
                raise ValueError("dialogue_text is not allowed for action")
        elif self.kind == "dialogue":
            if self.dialogue_text is None:
                raise ValueError("dialogue_text is required")
            if self.action is not None:
                raise ValueError("action is not allowed for dialogue")
        else:
            if self.dialogue_text is None:
                raise ValueError("dialogue_text is required")
            if self.action is None:
                raise ValueError("action is required")
        return self


class OpeningNarrationResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    role: str = "assistant"
    content: str
    status: str = "completed"
    meta: dict[str, Any] = Field(default_factory=dict)


class TurnResultResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action_result: dict[str, Any] | None = None
    narration: dict[str, Any] | None = None
    advanced: bool
    encounter: dict[str, Any] | None = None
    declaration_message_id: str | None = None
    reply_message_id: str | None = None
    status: Literal["success", "partial"] = "success"
    outcomes: list[dict[str, Any]] = Field(default_factory=list)
    completed_ids: list[str] = Field(default_factory=list)
    rejected_ids: list[str] = Field(default_factory=list)
    remaining_encounter: dict[str, Any] | None = None


__all__ = [
    "StartTurnAction",
    "UpdateDraftAction",
    "PreviewDraftAction",
    "CancelTurnAction",
    "RestartTurnAction",
    "CommitTurnAction",
    "TurnWorkflowAction",
    "TurnActionReq",
    "TurnDeclarationReq",
    "OpeningNarrationResp",
    "TurnResultResp",
    "DraftActionStep",
    "DraftBonusStep",
    "DraftCastStep",
    "DraftCheckStep",
    "DraftEndTurnStep",
    "DraftMoveStep",
    "DraftReactionStep",
    "DraftResourceStep",
    "DraftSaveStep",
    "DraftPlanStep",
    "TurnDraft",
    "TurnDraftCancelReq",
    "TurnDraftCommitReq",
    "TurnDraftConflict",
    "TurnDraftIdentity",
    "TurnDraftOperationResp",
    "TurnDraftPlan",
    "TurnDraftPreviewReq",
    "TurnDraftPreviewResp",
    "TurnDraftRestartReq",
    "TurnDraftResumeReq",
    "TurnDraftStartReq",
    "TurnDraftUpdateReq",
    "TurnDraftValidation",
    "CommittedTurnResp",
    "TurnResolution",
    "TurnReceipt",
    "TurnCommitResultResp",
]
