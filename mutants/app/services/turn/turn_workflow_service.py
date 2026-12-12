from __future__ import annotations

import copy
import random
from typing import Any

from pydantic import BaseModel, ValidationError

from app.intelligence.tools import ToolError
from app.schemas.action_economy import adapt_draft_plan
from app.schemas.turn import DraftActionStep, TurnDraft, TurnDraftCommitReq
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.services.tool_service import UnknownToolError
from app.services.turn.turn_workflow_display import (
    build_commit_payload,
    committed_success_result,
    mark_committed_effects,
)
from app.services.turn.turn_workflow_projection import replay_committed_result
from app.type_defs import ActionEconomyProtocol, DiceRngProtocol, SessionStore, ToolServiceProtocol


def _json_object(value: object, label: str) -> dict[str, Any]:
    if isinstance(value, BaseModel):
        value = value.model_dump(mode="json")
    if not isinstance(value, dict):
        raise TurnWorkflowError(f"{label} must serialize to a JSON object")
    return dict(value)


class TurnWorkflowError(ValueError):
    pass


class TurnWorkflowService:
    def __init__(
        self,
        tool_service: ToolServiceProtocol,
        store: SessionStore,
        *,
        action_economy: ActionEconomyProtocol | None = None,
        rng: DiceRngProtocol | None = None,
    ) -> None:
        self.tool_service = tool_service
        self.store = store
        self.action_economy = action_economy
        self.rng = rng

    def commit_draft(
        self,
        session_id: str,
        request: TurnDraftCommitReq | dict[str, Any] | str,
        revision: int | None = None,
    ) -> dict[str, Any]:
        if isinstance(request, str):
            if revision is None:
                raise TurnWorkflowError("revision is required")
            request = TurnDraftCommitReq(draft_id=request, revision=revision)
        if not isinstance(request, TurnDraftCommitReq):
            try:
                request = TurnDraftCommitReq.model_validate(request)
            except ValidationError as exc:
                raise TurnWorkflowError(str(exc)) from exc

        try:
            raw_live = self.store.get_turn_draft(session_id, request.draft_id)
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

        identity = f"{request.draft_id}:{request.revision}"
        replayed = self.store.get_committed_turn(session_id, identity)
        if replayed is not None:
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
        if live.lifecycle != "active":
            raise TurnWorkflowError(
                f"draft_not_active: draft={request.draft_id} "
                f"revision={request.revision} current_revision={live.revision}"
            )
        if not live.validation.valid:
            raise TurnWorkflowError("Draft validation failed")

        plan_data = live.plan.model_dump(mode="json")
        draft_steps = live.plan.steps
        steps = plan_data["steps"]
        outcomes: list[dict[str, Any]] = []
        tool_results: list[dict[str, Any]] = []

        prepared = None
        action_plan = None
        if draft_steps:
            try:
                action_plan = adapt_draft_plan(plan_data)
            except (ValidationError, ValueError) as exc:
                raise TurnWorkflowError(str(exc)) from exc
            if self.action_economy is None:
                raise TurnWorkflowError("Action economy service unavailable")
            try:
                prepared = self.action_economy.prepare_plan(session_id, action_plan)
            except Exception as exc:
                raise TurnWorkflowError(str(exc)) from exc

        for step in draft_steps:
            tool_name = step.tool
            if (
                tool_name is None
                and isinstance(step, DraftActionStep)
                and step.action_id == "attack"
            ):
                tool_name = "attack"
            if tool_name is not None:
                if tool_name == "attack" and not step.target_id:
                    raise TurnWorkflowError("Target not found")
                try:
                    self.tool_service.preflight(
                        tool_name,
                        step.args or "",
                        context={
                            "session_id": session_id,
                            "target_id": step.target_id,
                            "target_ids": step.target_ids,
                            "actor_id": live.plan.actor_id,
                            "action_economy": self.action_economy,
                            "store": self.store,
                        },
                    )
                except (ToolError, UnknownToolError) as exc:
                    raise TurnWorkflowError(str(exc)) from exc

        pending_effects: list[dict[str, Any]] = []
        commit_rng = self.rng if self.rng is not None else random.Random()
        for index, step in enumerate(draft_steps, start=1):
            step_id = f"step-{index}"
            tool_name = step.tool
            target_id = step.target_id
            step_data = step.model_dump(mode="json")
            if tool_name is None and isinstance(step, DraftActionStep):
                if step.action_id == "attack":
                    tool_name = "attack"

            if tool_name in {"roll", "attack"}:
                try:
                    result = self.tool_service.invoke(
                        tool_name,
                        step.args or "",
                        context={
                            "session_id": session_id,
                            "target_id": target_id,
                            "actor_id": live.plan.actor_id,
                            "action_economy": self.action_economy,
                            "store": self.store,
                            "defer_effects": True,
                            "rng": commit_rng,
                        },
                    )
                except (ToolError, UnknownToolError) as exc:
                    raise TurnWorkflowError(str(exc)) from exc
                tool_results.append({"step_id": step_id, "result": result})
                outcomes.append(
                    {
                        "step_id": step_id,
                        "status": "completed",
                        "step": step_data,
                        "result": result,
                    }
                )
                if isinstance(result, dict):
                    candidate = (result.get("meta") or {}).get("pending_effect")
                    if isinstance(candidate, dict):
                        pending_effects.append(candidate)
            else:
                outcomes.append({"step_id": step_id, "status": "completed", "step": step_data})

        if action_plan is not None and prepared is not None:
            if self.action_economy is None:
                raise TurnWorkflowError("Action economy service unavailable")
            try:
                prepared = self.action_economy.prepare_commit(
                    action_plan,
                    prepared.encounter,
                    character=prepared.character,
                    npc_profile=prepared.npc_profile,
                    rng=commit_rng,
                    pending_effects=pending_effects,
                )
            except ActionEconomyError as exc:
                raise TurnWorkflowError(str(exc)) from exc
            resolved_steps = list(prepared.resolved_steps)
            for index, outcome in enumerate(outcomes):
                if index < len(resolved_steps) and outcome.get("result") is None:
                    outcome["result"] = resolved_steps[index].model_dump(mode="json")
                outcome["status"] = "completed"

        character_value = None
        encounter_value = None
        economy_value = None
        audit = None
        if prepared is not None:
            if prepared.character is not None:
                character_value = _json_object(prepared.character, "Prepared character")
            if prepared.encounter is not None:
                encounter_value = _json_object(prepared.encounter, "Prepared encounter")
                economy_value = dict(encounter_value)
                target_id = encounter_value.get("id")
                if isinstance(target_id, str) and target_id:
                    audit = {
                        "source": "turn",
                        "command": "commit",
                        "target_type": "encounter",
                        "target_id": target_id,
                        "outcome": "success",
                        "reason": "whole turn committed",
                    }

        commit_outcomes = copy.deepcopy(outcomes)
        commit_tool_results = copy.deepcopy(tool_results)
        commit_pending_effects = copy.deepcopy(pending_effects)
        mark_committed_effects(commit_tool_results, commit_outcomes)
        commit_kwargs = build_commit_payload(
            draft_id=request.draft_id,
            revision=request.revision,
            prompt=live.prompt,
            dialogue=None,
            plan=plan_data,
            outcomes=commit_outcomes,
            tool_results=commit_tool_results,
            pending_effects=commit_pending_effects,
            character=character_value,
            encounter=encounter_value,
            economy=economy_value,
            audit=audit,
        )

        try:
            committed = self.store.commit_turn(session_id, **commit_kwargs)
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
            committed["identity"] = identity

        receipt_data = committed.get("receipt") if isinstance(committed, dict) else None
        return committed_success_result(
            outcomes=commit_outcomes,
            steps=steps,
            encounter=encounter_value,
            committed=committed,
            receipt=receipt_data,
            identity=identity,
        )


__all__ = ["TurnWorkflowError", "TurnWorkflowService"]
