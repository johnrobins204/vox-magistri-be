from __future__ import annotations

import re
from typing import Any

from pydantic import ValidationError

from app.schemas.turn import (
    DraftActionStep,
    DraftBonusStep,
    DraftCastStep,
    DraftCheckStep,
    DraftEndTurnStep,
    DraftMoveStep,
    DraftReactionStep,
    DraftResourceStep,
    DraftSaveStep,
    TurnDraftPlan,
)
from app.schemas.turn_plan import TurnPlanProposal


class PlanningError(ValueError):
    """Raised when model output cannot be accepted as one strict turn plan."""


TurnPlanError = PlanningError
TurnPlanContractError = PlanningError


_FENCE = re.compile(
    r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
    re.DOTALL,
)
_STEP_ORDER = {
    "move": 0,
    "action": 1,
    "bonus": 2,
    "reaction": 3,
    "check": 4,
    "save": 5,
    "cast": 6,
    "resource": 7,
    "end-turn": 8,
}


def parse_turn_plan_output(text: str) -> TurnPlanProposal:
    if not isinstance(text, str):
        raise PlanningError("planner output must be a string")

    matches = list(re.finditer(r"```", text))
    if len(matches) != 2:
        raise PlanningError("planner output must contain exactly one fenced JSON block")

    match = _FENCE.fullmatch(text)
    if match is None:
        raise PlanningError("planner output must contain only one fenced JSON block")

    try:
        proposal = TurnPlanProposal.model_validate_json(match.group(1))
    except ValidationError as exc:
        raise PlanningError("planner output failed strict plan validation") from exc

    if proposal.plan is None:
        raise PlanningError("planner output did not include a proposal plan")
    return _normalize_proposal(proposal)


parse_turn_plan_json = parse_turn_plan_output


def normalize_turn_plan(plan: TurnDraftPlan | dict[str, Any]) -> TurnDraftPlan:
    if isinstance(plan, TurnDraftPlan):
        dumped = plan.model_dump(mode="json")
    elif isinstance(plan, dict):
        dumped = dict(plan)
    else:
        raise PlanningError("proposal plan must be a TurnDraftPlan or dictionary")

    try:
        copied = TurnDraftPlan.model_validate(dumped)
    except ValidationError as exc:
        raise PlanningError("proposal plan failed strict draft-plan validation") from exc

    step_classes = (
        DraftMoveStep,
        DraftActionStep,
        DraftBonusStep,
        DraftReactionStep,
        DraftCheckStep,
        DraftSaveStep,
        DraftCastStep,
        DraftResourceStep,
        DraftEndTurnStep,
    )
    del step_classes  # types are intentionally retained by TurnDraftPlan validation
    steps = sorted(copied.steps, key=lambda step: _STEP_ORDER.get(step.kind, 99))
    return TurnDraftPlan(
        actor_id=copied.actor_id,
        ruleset=copied.ruleset,
        steps=[step.model_copy(deep=True) for step in steps],
    )


def _normalize_proposal(proposal: TurnPlanProposal) -> TurnPlanProposal:
    if proposal.plan is None:
        raise PlanningError("planner output did not include a proposal plan")
    normalized = normalize_turn_plan(proposal.plan)
    return TurnPlanProposal(
        explanation=proposal.explanation,
        plan=normalized,
        retryable=proposal.retryable,
        lookup=proposal.lookup,
    )


__all__ = [
    "PlanningError",
    "TurnPlanError",
    "TurnPlanContractError",
    "normalize_turn_plan",
    "parse_turn_plan_json",
    "parse_turn_plan_output",
]
