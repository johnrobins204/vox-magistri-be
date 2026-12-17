from __future__ import annotations

import random
from typing import Any

from app.schemas.turn import TurnDraftCommitReq
from app.services.turn.turn_workflow_commit import (
    TurnWorkflowError,
    _StepExecutionContext,
    build_persisted_commit,
    ensure_commit_ready,
    execute_steps,
    load_commit_draft,
    normalize_commit_request,
    persist_commit,
    preflight_steps,
    prepare_action_plan,
    prepare_commit_state,
    replay_commit,
)
from app.services.turn.turn_workflow_display import (
    committed_success_result,
)
from app.type_defs import ActionEconomyProtocol, DiceRngProtocol, SessionStore, ToolServiceProtocol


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
        request = normalize_commit_request(request, revision)
        live = load_commit_draft(self.store, session_id, request)
        replayed = replay_commit(self.store, session_id, request)
        if replayed is not None:
            return replayed
        ensure_commit_ready(live, request)

        plan_data = live.plan.model_dump(mode="json")
        steps = plan_data["steps"]
        prepare_plan = self.action_economy.prepare_plan if self.action_economy is not None else None
        action_plan, prepared = prepare_action_plan(
            session_id,
            plan_data,
            prepare_plan,
        )
        preflight_steps(
            live,
            session_id,
            self.tool_service,
            self.store,
            self.action_economy,
        )
        commit_rng = self.rng if self.rng is not None else random.Random()
        execution = execute_steps(
            _StepExecutionContext(
                session_id=session_id,
                live=live,
                tool_service=self.tool_service,
                store=self.store,
                action_economy=self.action_economy,
                rng=commit_rng,
            )
        )
        prepare_commit = (
            self.action_economy.prepare_commit if self.action_economy is not None else None
        )
        _, state = prepare_commit_state(
            action_plan,
            prepared,
            execution,
            prepare_commit=prepare_commit,
            rng=commit_rng,
        )
        commit_kwargs = build_persisted_commit(request, live, plan_data, execution, state)
        committed = persist_commit(self.store, session_id, request, commit_kwargs)
        receipt_data = committed.get("receipt") if isinstance(committed, dict) else None
        return committed_success_result(
            outcomes=commit_kwargs["prepared_turn"]["outcomes"],
            steps=steps,
            encounter=state.encounter,
            committed=committed,
            receipt=receipt_data,
            identity=f"{request.draft_id}:{request.revision}",
        )


__all__ = ["TurnWorkflowError", "TurnWorkflowService"]
