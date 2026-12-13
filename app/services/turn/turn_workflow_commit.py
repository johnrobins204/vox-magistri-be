from __future__ import annotations

import copy
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, ValidationError

from app.intelligence.tools import ToolError
from app.schemas.action_economy import ActionEconomyPlan, ActionStep
from app.schemas.turn import TurnDraft, TurnDraftCommitReq
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.services.tool_service import UnknownToolError
from app.services.turn.turn_workflow_display import (
    build_commit_payload,
    mark_committed_effects,
)
from app.services.turn.turn_workflow_projection import replay_committed_result
from app.type_defs import ActionEconomyProtocol, DiceRngProtocol, SessionStore, ToolServiceProtocol


class TurnWorkflowError(ValueError):
    pass


@dataclass
class CommitExecution:
    outcomes: list[dict[str, Any]]
    tool_results: list[dict[str, Any]]
    pending_effects: list[dict[str, Any]]


@dataclass
class PreparedCommitState:
    character: dict[str, Any] | None
    encounter: dict[str, Any] | None
    economy: dict[str, Any] | None
    audit: dict[str, Any] | None


def _json_object(value: object, label: str) -> dict[str, Any]:
    if isinstance(value, BaseModel):
        value = value.model_dump(mode="json")
    if not isinstance(value, dict):
        raise TurnWorkflowError(f"{label} must serialize to a JSON object")
    return dict(value)


def normalize_commit_request(
    request: TurnDraftCommitReq | dict[str, Any] | str,
    revision: int | None,
) -> TurnDraftCommitReq:
    if isinstance(request, str):
        if revision is None:
            raise TurnWorkflowError("revision is required")
        return TurnDraftCommitReq(draft_id=request, revision=revision)
    if isinstance(request, TurnDraftCommitReq):
        return request
    try:
        return TurnDraftCommitReq.model_validate(request)
    except ValidationError as exc:
        raise TurnWorkflowError(str(exc)) from exc


def load_commit_draft(
    store: SessionStore,
    session_id: str,
    request: TurnDraftCommitReq,
) -> TurnDraft:
    try:
        raw_live = store.get_turn_draft(session_id, request.draft_id)
    except KeyError as exc:
        raise TurnWorkflowError(f"draft_not_found: draft={request.draft_id}") from exc
    except ValueError as exc:
        text = str(exc)
        code = "stale_revision" if "stale" in text.lower() else "draft_not_active"
        raise TurnWorkflowError(
            f"{code}: draft={request.draft_id} revision={request.revision}"
        ) from exc
    if raw_live is None:
        raise TurnWorkflowError(f"draft_not_found: draft={request.draft_id}")
    try:
        live = TurnDraft.model_validate(raw_live)
    except ValidationError as exc:
        raise TurnWorkflowError("Draft validation failed") from exc
    if live.draft_id != request.draft_id:
        raise TurnWorkflowError(f"draft_not_found: draft={request.draft_id}")
    if live.revision != request.revision:
        raise TurnWorkflowError(
            f"stale_revision: draft={request.draft_id} "
            f"revision={request.revision} current_revision={live.revision}"
        )
    return live


def replay_commit(
    store: SessionStore,
    session_id: str,
    request: TurnDraftCommitReq,
) -> dict[str, Any] | None:
    identity = f"{request.draft_id}:{request.revision}"
    replayed = store.get_committed_turn(session_id, identity)
    if replayed is None:
        return None
    if (
        replayed.get("draft_id") != request.draft_id
        or replayed.get("revision") != request.revision
        or replayed.get("identity") != identity
    ):
        raise TurnWorkflowError(
            f"stale_revision: draft={request.draft_id} revision={request.revision}"
        )
    return replay_committed_result(
        replayed,
        identity=identity,
        draft_id=request.draft_id,
        revision=request.revision,
    )


def ensure_commit_ready(live: TurnDraft, request: TurnDraftCommitReq) -> None:
    if live.lifecycle != "active":
        raise TurnWorkflowError(
            f"draft_not_active: draft={request.draft_id} "
            f"revision={request.revision} current_revision={live.revision}"
        )
    if not live.validation.valid:
        raise TurnWorkflowError("Draft validation failed")


def prepare_action_plan(
    session_id: str,
    plan_data: dict[str, Any],
    prepare_plan: Callable[[str, Any], Any] | None,
) -> tuple[Any | None, Any | None]:
    if not plan_data["steps"]:
        return None, None
    try:
        action_plan = ActionEconomyPlan.model_validate(plan_data)
    except (ValidationError, ValueError) as exc:
        raise TurnWorkflowError(str(exc)) from exc
    if prepare_plan is None:
        raise TurnWorkflowError("Action economy service unavailable")
    try:
        prepared = prepare_plan(session_id, action_plan)
    except Exception as exc:
        raise TurnWorkflowError(str(exc)) from exc
    return action_plan, prepared


def _tool_name(step: ActionStep | Any) -> str | None:
    tool_name = step.tool
    if tool_name is None and isinstance(step, ActionStep) and step.action_id == "attack":
        return "attack"
    return tool_name


def preflight_steps(
    live: TurnDraft,
    session_id: str,
    tool_service: ToolServiceProtocol,
    store: SessionStore,
    action_economy: ActionEconomyProtocol | None,
) -> None:
    for step in live.plan.steps:
        tool_name = _tool_name(step)
        if tool_name is None:
            continue
        if tool_name == "attack" and not step.target_id:
            raise TurnWorkflowError("Target not found")
        try:
            tool_service.preflight(
                tool_name,
                step.args or "",
                context={
                    "session_id": session_id,
                    "target_id": step.target_id,
                    "target_ids": step.target_ids,
                    "actor_id": live.plan.actor_id,
                    "action_economy": action_economy,
                    "store": store,
                },
            )
        except (ToolError, UnknownToolError) as exc:
            raise TurnWorkflowError(str(exc)) from exc


def _execute_tool_step(
    tool_name: str,
    step_id: str,
    step: ActionStep | Any,
    *,
    session_id: str,
    live: TurnDraft,
    tool_service: ToolServiceProtocol,
    store: SessionStore,
    action_economy: ActionEconomyProtocol | None,
    rng: DiceRngProtocol,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any] | None]:
    try:
        result = tool_service.invoke(
            tool_name,
            step.args or "",
            context={
                "session_id": session_id,
                "target_id": step.target_id,
                "target_ids": step.target_ids,
                "actor_id": live.plan.actor_id,
                "action_economy": action_economy,
                "store": store,
                "defer_effects": True,
                "rng": rng,
            },
        )
    except (ToolError, UnknownToolError) as exc:
        raise TurnWorkflowError(str(exc)) from exc
    tool_result = {"step_id": step_id, "result": result}
    outcome = {
        "step_id": step_id,
        "status": "completed",
        "step": step.model_dump(mode="json"),
        "result": result,
    }
    pending = (result.get("meta") or {}).get("pending_effect") if isinstance(result, dict) else None
    return tool_result, outcome, pending if isinstance(pending, dict) else None


def execute_steps(
    live: TurnDraft,
    session_id: str,
    tool_service: ToolServiceProtocol,
    store: SessionStore,
    action_economy: ActionEconomyProtocol | None,
    rng: DiceRngProtocol,
) -> CommitExecution:
    execution = CommitExecution([], [], [])
    for index, step in enumerate(live.plan.steps, start=1):
        step_id = f"step-{index}"
        tool_name = _tool_name(step)
        if tool_name not in {"roll", "attack"}:
            execution.outcomes.append(
                {
                    "step_id": step_id,
                    "status": "completed",
                    "step": step.model_dump(mode="json"),
                }
            )
            continue
        tool_result, outcome, pending = _execute_tool_step(
            tool_name,
            step_id,
            step,
            session_id=session_id,
            live=live,
            tool_service=tool_service,
            store=store,
            action_economy=action_economy,
            rng=rng,
        )
        execution.tool_results.append(tool_result)
        execution.outcomes.append(outcome)
        if pending is not None:
            execution.pending_effects.append(pending)
    return execution


def prepare_commit_state(
    action_plan: Any | None,
    prepared: Any | None,
    execution: CommitExecution,
    *,
    prepare_commit: Callable[..., Any] | None,
    rng: DiceRngProtocol,
) -> tuple[Any | None, PreparedCommitState]:
    if action_plan is not None and prepared is not None:
        if prepare_commit is None:
            raise TurnWorkflowError("Action economy service unavailable")
        prepared = _prepare_resolved_commit(
            action_plan,
            prepared,
            execution,
            prepare_commit,
            rng,
        )
    return prepared, _serialize_commit_state(prepared)


def _prepare_resolved_commit(
    action_plan: Any,
    prepared: Any,
    execution: CommitExecution,
    prepare_commit: Callable[..., Any],
    rng: DiceRngProtocol,
) -> Any:
    try:
        prepared = prepare_commit(
            action_plan,
            prepared.encounter,
            character=prepared.character,
            npc_profile=prepared.npc_profile,
            rng=rng,
            pending_effects=execution.pending_effects,
        )
    except ActionEconomyError as exc:
        raise TurnWorkflowError(str(exc)) from exc
    resolved_steps = list(prepared.resolved_steps)
    for index, outcome in enumerate(execution.outcomes):
        if index < len(resolved_steps) and outcome.get("result") is None:
            outcome["result"] = resolved_steps[index].model_dump(mode="json")
        outcome["status"] = "completed"
    return prepared


def _serialize_commit_state(prepared: Any | None) -> PreparedCommitState:
    if prepared is None:
        return PreparedCommitState(None, None, None, None)
    character = (
        _json_object(prepared.character, "Prepared character")
        if prepared.character is not None
        else None
    )
    if prepared.encounter is None:
        return PreparedCommitState(character, None, None, None)
    encounter = _json_object(prepared.encounter, "Prepared encounter")
    target_id = encounter.get("id")
    audit = None
    if isinstance(target_id, str) and target_id:
        audit = {
            "source": "turn",
            "command": "commit",
            "target_type": "encounter",
            "target_id": target_id,
            "outcome": "success",
            "reason": "whole turn committed",
        }
    return PreparedCommitState(character, encounter, dict(encounter), audit)


def build_persisted_commit(
    request: TurnDraftCommitReq,
    live: TurnDraft,
    plan_data: dict[str, Any],
    execution: CommitExecution,
    state: PreparedCommitState,
) -> dict[str, Any]:
    outcomes = copy.deepcopy(execution.outcomes)
    tool_results = copy.deepcopy(execution.tool_results)
    pending_effects = copy.deepcopy(execution.pending_effects)
    mark_committed_effects(tool_results, outcomes)
    return build_commit_payload(
        draft_id=request.draft_id,
        revision=request.revision,
        prompt=live.prompt,
        dialogue=None,
        plan=plan_data,
        outcomes=outcomes,
        tool_results=tool_results,
        pending_effects=pending_effects,
        character=state.character,
        encounter=state.encounter,
        economy=state.economy,
        audit=state.audit,
    )


def persist_commit(
    store: SessionStore,
    session_id: str,
    request: TurnDraftCommitReq,
    commit_kwargs: dict[str, Any],
) -> dict[str, Any]:
    try:
        committed = store.commit_turn(session_id, **commit_kwargs)
    except (KeyError, ValueError) as exc:
        text = str(exc)
        if "stale" in text.lower():
            code = "stale_revision"
        elif "not active" in text.lower():
            code = "draft_not_active"
        else:
            code = "stale_revision"
        raise TurnWorkflowError(
            f"{code}: draft={request.draft_id} revision={request.revision}"
        ) from exc
    except (OSError, RuntimeError, TimeoutError) as exc:
        raise TurnWorkflowError(str(exc)) from exc
    if isinstance(committed, dict) and "identity" not in committed:
        committed["identity"] = f"{request.draft_id}:{request.revision}"
    return committed


__all__ = [
    "TurnWorkflowError",
    "build_persisted_commit",
    "ensure_commit_ready",
    "execute_steps",
    "load_commit_draft",
    "normalize_commit_request",
    "persist_commit",
    "preflight_steps",
    "prepare_action_plan",
    "prepare_commit_state",
    "replay_commit",
]
