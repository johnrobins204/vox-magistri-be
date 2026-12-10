from __future__ import annotations

import random
from typing import Any
from uuid import uuid4

from pydantic import ValidationError

from app.intelligence.tools import ToolError
from app.schemas.action_economy import ActionEconomyPlan, adapt_draft_plan
from app.schemas.turn import (
    TurnDeclarationReq,
    TurnDraftCommitReq,
    TurnDraftPreviewResp,
)
from app.services.action_economy_transitions import ActionEconomyError
from app.services.encounter_service import EncounterError
from app.services.logger import get_logger
from app.services.tool_service import UnknownToolError
from app.services.turn_workflow_display import (
    build_commit_payload,
    committed_success_result,
    display_narration,
    mark_committed_effects,
    partial_turn_result,
    success_turn_result,
)
from app.services.turn_workflow_projection import replay_committed_result
from app.services.world_mining import mine_reply
from app.type_defs import (
    AdjudicationPipelineProtocol,
    EncounterServiceProtocol,
    MessageKind,
    SessionStore,
    ToolServiceProtocol,
)

logger = get_logger(__name__)


class TurnWorkflowError(ValueError):
    pass


class TurnWorkflowService:
    def __init__(
        self,
        tool_service: ToolServiceProtocol,
        store: SessionStore,
        encounter_service: EncounterServiceProtocol,
        world_store: Any | None = None,
        mention_stoplist: tuple[str, ...] | list[str] | None = None,
        action_economy: Any | None = None,
        draft_service: Any | None = None,
        rng: Any | None = None,
        pipeline: AdjudicationPipelineProtocol | None = None,
        plan_guide: Any | None = None,
    ):
        self.tool_service = tool_service
        self.store = store
        self.encounter_service = encounter_service
        self.world_store = world_store
        self.mention_stoplist = mention_stoplist or ()
        self.action_economy = action_economy
        self.draft_service = draft_service
        self.rng = rng
        self.pipeline = pipeline
        self.plan_guide = plan_guide

    def execute(
        self,
        session_id: str,
        declaration: TurnDeclarationReq | dict[str, Any],
        *,
        advance: bool = False,
        draft_id: str | None = None,
        revision: int | None = None,
    ) -> dict[str, Any]:
        try:
            declaration = TurnDeclarationReq.model_validate(declaration)
        except ValidationError as exc:
            raise TurnWorkflowError(str(exc)) from exc

        if declaration.action is not None and declaration.action.plan is not None:
            if draft_id is None or revision is None:
                raise TurnWorkflowError("Structured turns require the live draft commit boundary")
            return self.commit_draft(
                session_id,
                TurnDraftCommitReq(draft_id=draft_id, revision=revision),
                declaration=declaration,
            )

        action_result = None
        plan = None
        outcomes: list[dict[str, Any]] = []
        completed_ids: list[str] = []
        rejected_ids: list[str] = []
        pending_effect = None

        if declaration.action is not None:
            action = declaration.action
            if action.plan is not None:
                plan = action.plan
            elif action.tool == "roll":
                try:
                    action_result = self.tool_service.invoke(
                        "roll",
                        action.args or "",
                        context={
                            "session_id": session_id,
                            "target_id": action.target_id,
                        },
                    )
                except (ToolError, UnknownToolError) as exc:
                    raise TurnWorkflowError(str(exc)) from exc
            else:
                if self.action_economy is not None:
                    plan = ActionEconomyPlan(
                        actor_id=self._actor_id(session_id),
                        ruleset="5.5e",
                        steps=[{"kind": "action", "action_id": "attack"}],
                    )
                    self._preflight(session_id, plan)
                try:
                    action_result = self.tool_service.invoke(
                        "attack",
                        action.args or "",
                        context={
                            "session_id": session_id,
                            "target_id": action.target_id,
                            "action_economy": None,
                        },
                    )
                except (ToolError, UnknownToolError) as exc:
                    raise TurnWorkflowError(str(exc)) from exc
                if self.action_economy is not None:
                    if isinstance(action_result, dict):
                        candidate = action_result.get("meta", {}).get("pending_effect")
                        if isinstance(candidate, dict):
                            pending_effect = candidate

        if plan is not None:
            self._preflight(session_id, plan)
            for index, step in enumerate(plan.steps, start=1):
                step_id = f"step-{index}"
                single = ActionEconomyPlan(
                    actor_id=plan.actor_id,
                    ruleset=plan.ruleset,
                    steps=[step],
                )
                try:
                    committed = self._commit_step(
                        session_id,
                        single,
                        pending_effect=pending_effect,
                    )
                except (ActionEconomyError, ToolError, UnknownToolError) as exc:
                    rejected_ids.append(step_id)
                    outcomes.append({"step_id": step_id, "status": "rejected", "reason": str(exc)})
                    remaining = self._remaining_encounter(session_id)
                    return partial_turn_result(
                        action_result, remaining, outcomes, completed_ids, rejected_ids
                    )
                except (
                    KeyError,
                    OSError,
                    RuntimeError,
                    TimeoutError,
                    ValueError,
                    ValidationError,
                ) as exc:
                    rejected_ids.append(step_id)
                    outcomes.append({"step_id": step_id, "status": "rejected", "reason": str(exc)})
                    remaining = self._remaining_encounter(session_id)
                    return partial_turn_result(
                        action_result, remaining, outcomes, completed_ids, rejected_ids
                    )
                completed_ids.append(step_id)
                outcomes.append(
                    {
                        "step_id": step_id,
                        "status": "completed",
                        "step": step.model_dump(mode="json"),
                        "result": committed,
                    }
                )

        if plan is not None and declaration.action is not None:
            action_result = {
                "text": " ".join(
                    str(outcome.get("step", {}).get("kind") or outcome["step_id"])
                    for outcome in outcomes
                ),
                "meta": {"plan": True, "outcomes": outcomes},
            }

        parts = []
        if declaration.dialogue_text:
            parts.append(declaration.dialogue_text)
        if action_result is not None:
            action_text = action_result.get("text") if isinstance(action_result, dict) else None
            if isinstance(action_text, str) and action_text:
                parts.append(action_text)
        composed_text = "\n".join(parts)

        try:
            narration = self.tool_service.invoke(
                "narrate",
                composed_text,
                context={"session_id": session_id},
            )
        except (ToolError, UnknownToolError) as exc:
            raise TurnWorkflowError(str(exc)) from exc

        declaration_message_id = str(uuid4())
        reply_message_id = str(uuid4())
        declaration_content = (
            declaration.dialogue_text
            if declaration.dialogue_text is not None
            else (
                declaration.action.args
                if declaration.action is not None and declaration.action.args is not None
                else ""
            )
        )

        self.store.create_message(
            session_id,
            declaration_message_id,
            {
                "role": "user",
                "content": declaration_content,
                "meta": {"kind": MessageKind.NARRATIVE.value},
            },
            status="completed",
        )
        narration_meta = dict(narration.get("meta") or {})
        narration_meta.update(
            {
                "kind": MessageKind.NARRATIVE.value,
                "reply_to": declaration_message_id,
            }
        )
        self.store.create_message(
            session_id,
            reply_message_id,
            {
                "role": "assistant",
                "content": narration["text"],
                "meta": narration_meta,
            },
            status="completed",
        )

        encounter = None
        advanced = False
        if advance:
            try:
                encounter = self.encounter_service.advance(session_id)
                advanced = True
            except EncounterError:
                encounter = None
                advanced = False
        if encounter is None:
            encounter = self._remaining_encounter(session_id)

        if self.world_store is not None:
            try:
                mine_reply(
                    self.world_store,
                    session_id=session_id,
                    reply_id=reply_message_id,
                    text=narration["text"],
                    stoplist=self.mention_stoplist,
                )
            except Exception:
                pass

        return success_turn_result(
            action_result=action_result,
            narration=narration,
            advanced=advanced,
            encounter=encounter,
            declaration_message_id=declaration_message_id,
            reply_message_id=reply_message_id,
            outcomes=outcomes,
            completed_ids=completed_ids,
        )

    def commit_draft(
        self,
        session_id: str,
        request: TurnDraftCommitReq | dict[str, Any] | str,
        revision: int | None = None,
        *,
        declaration: TurnDeclarationReq | dict[str, Any] | None = None,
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

        if callable(getattr(self.store, "get_turn_draft", None)):
            try:
                live = self.store.get_turn_draft(session_id, request.draft_id)
            except KeyError as exc:
                raise TurnWorkflowError(f"draft_not_found: draft={request.draft_id}") from exc
            except ValueError as exc:
                text = str(exc)
                code = "stale_revision" if "stale" in text.lower() else "draft_not_active"
                raise TurnWorkflowError(
                    f"{code}: draft={request.draft_id} revision={request.revision}"
                ) from exc
        else:
            live = None
        if live is None:
            raise TurnWorkflowError(f"draft_not_found: draft={request.draft_id}")
        if live.get("draft_id") != request.draft_id:
            raise TurnWorkflowError(f"draft_not_found: draft={request.draft_id}")
        if live.get("revision") != request.revision:
            raise TurnWorkflowError(
                f"stale_revision: draft={request.draft_id} "
                f"revision={request.revision} current_revision={live.get('revision')}"
            )
        identity = f"{request.draft_id}:{request.revision}"
        get_committed = getattr(self.store, "get_committed_turn", None)
        if callable(get_committed):
            replayed = get_committed(session_id, identity)
            if replayed is not None:
                if (
                    replayed.get("draft_id") != request.draft_id
                    or replayed.get("revision") != request.revision
                    or replayed.get("identity") != identity
                ):
                    raise TurnWorkflowError(
                        f"stale_revision: draft={request.draft_id} " f"revision={request.revision}"
                    )
                return replay_committed_result(
                    replayed,
                    identity=identity,
                    draft_id=request.draft_id,
                    revision=request.revision,
                )
        if live.get("lifecycle") != "active":
            raise TurnWorkflowError(
                f"draft_not_active: draft={request.draft_id} "
                f"revision={request.revision} current_revision={live.get('revision')}"
            )
        validation = live.get("validation") or {}
        if validation.get("valid") is False:
            raise TurnWorkflowError("Draft validation failed")

        if self.draft_service is not None:
            lock = getattr(self.draft_service, "lock_commit", None)
            if callable(lock):
                try:
                    lock(session_id, request.draft_id, request.revision)
                except (OSError, RuntimeError, TimeoutError) as exc:
                    raise TurnWorkflowError(str(exc)) from exc

        plan_data = live.get("plan") or {}
        steps = plan_data.get("steps") or []
        outcomes: list[dict[str, Any]] = []
        tool_results: list[dict[str, Any]] = []

        prepared = None
        action_plan = None
        if steps:
            try:
                action_plan = adapt_draft_plan(plan_data)
            except ValidationError as exc:
                raise TurnWorkflowError(str(exc)) from exc
            except ValueError as exc:
                raise TurnWorkflowError(str(exc)) from exc

            if self.action_economy is None:
                raise TurnWorkflowError("Action economy service unavailable")

            raw_encounter = (
                self.store.get_encounter(session_id)
                if callable(getattr(self.store, "get_encounter", None))
                else None
            )
            try:
                prepare = getattr(self.action_economy, "prepare_plan", None)
                if callable(prepare):
                    try:
                        prepared = prepare(session_id, action_plan)
                    except (TypeError, AttributeError):
                        prepared = prepare(action_plan, raw_encounter)
                else:
                    prepared = self.action_economy.preview(action_plan, raw_encounter)
            except (ActionEconomyError, Exception) as exc:
                raise TurnWorkflowError(str(exc)) from exc

        # Tools and dynamic effects are commit-time only. Static preparation
        # above has already validated the whole plan and made no writes.
        tool_preflight = getattr(self.tool_service, "preflight", None)
        for step in steps:
            step_data = step if isinstance(step, dict) else step.model_dump(mode="json")
            tool_name = step_data.get("tool")
            if (
                tool_name is None
                and step_data.get("kind") == "action"
                and step_data.get("action_id") == "attack"
            ):
                tool_name = "attack"
            if tool_name is not None:
                if tool_name == "attack" and not step_data.get("target_id"):
                    raise TurnWorkflowError("Target not found")
                if not callable(tool_preflight):
                    raise TurnWorkflowError("Tool preflight unavailable")
                try:
                    tool_preflight(
                        tool_name,
                        step_data.get("args") or "",
                        context={
                            "session_id": session_id,
                            "target_id": step_data.get("target_id"),
                            "target_ids": step_data.get("target_ids"),
                            "actor_id": str(plan_data.get("actor_id") or "player"),
                            "action_economy": self.action_economy,
                            "store": self.store,
                        },
                    )
                except (ToolError, UnknownToolError) as exc:
                    raise TurnWorkflowError(str(exc)) from exc

        pending_effects: list[dict[str, Any]] = []
        commit_rng = self.rng if self.rng is not None else random.Random()
        for index, step in enumerate(steps, start=1):
            step_id = f"step-{index}"
            tool_name = step.get("tool") if isinstance(step, dict) else None
            args = step.get("args", "") if isinstance(step, dict) else ""
            target_id = step.get("target_id") if isinstance(step, dict) else None
            if tool_name is None:
                kind = step.get("kind") if isinstance(step, dict) else getattr(step, "kind", None)
                action_id = (
                    step.get("action_id")
                    if isinstance(step, dict)
                    else getattr(step, "action_id", None)
                )
                if kind == "action" and action_id == "attack":
                    tool_name = "attack"
                elif kind == "check" or kind == "save":
                    tool_name = None

            if tool_name in {"roll", "attack"}:
                try:
                    result = self.tool_service.invoke(
                        tool_name,
                        args or "",
                        context={
                            "session_id": session_id,
                            "target_id": target_id,
                            "actor_id": str(plan_data.get("actor_id") or "player"),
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
                        "step": step,
                        "result": result,
                    }
                )
                if isinstance(result, dict):
                    candidate = (result.get("meta") or {}).get("pending_effect")
                    if isinstance(candidate, dict):
                        pending_effects.append(candidate)
            else:
                outcomes.append({"step_id": step_id, "status": "completed", "step": step})

        if action_plan is not None and prepared is not None:
            prepare_commit = getattr(self.action_economy, "prepare_commit", None)
            if not callable(prepare_commit):
                resolved_steps = []
            else:
                try:
                    prepared = prepare_commit(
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
            character = getattr(prepared, "character", None)
            if character is not None:
                character_value = (
                    character.model_dump(mode="json")
                    if hasattr(character, "model_dump")
                    else dict(character)
                )
            encounter = getattr(prepared, "encounter", None)
            if encounter is not None:
                encounter_value = (
                    encounter.model_dump(mode="json")
                    if hasattr(encounter, "model_dump")
                    else dict(encounter)
                )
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

        identity = f"{request.draft_id}:{request.revision}"
        dialogue = None
        if declaration is not None:
            dialogue = (
                declaration.get("dialogue_text")
                if isinstance(declaration, dict)
                else declaration.dialogue_text
            )
        commit_kwargs = build_commit_payload(
            draft_id=request.draft_id,
            revision=request.revision,
            prompt=str(live.get("prompt") or ""),
            dialogue=dialogue,
            plan=plan_data,
            outcomes=outcomes,
            tool_results=tool_results,
            pending_effects=pending_effects,
            character=character_value,
            encounter=encounter_value,
            economy=economy_value,
            audit=audit,
        )
        mark_committed_effects(tool_results, outcomes)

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
            outcomes=outcomes,
            steps=steps,
            encounter=encounter_value,
            committed=committed,
            receipt=receipt_data,
            identity=identity,
        )

    commit_turn = commit_draft

    def start_draft(self, session_id: str, prompt: str = "", plan: Any = None):
        if self.store.get_session(session_id) is None:
            raise KeyError(session_id)
        return self.draft_service.start_turn(session_id, prompt, plan)

    def update_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        prompt: str | None = None,
        plan: Any = None,
    ):
        return self.draft_service.update_draft(
            session_id,
            draft_id,
            revision,
            prompt=prompt,
            plan=plan,
        )

    def preview_draft(self, session_id: str, draft_id: str, revision: int) -> TurnDraftPreviewResp:
        preview = getattr(self.draft_service, "preview", None)
        if callable(preview):
            try:
                return preview(session_id, draft_id, revision)
            except (
                KeyError,
                OSError,
                RuntimeError,
                TimeoutError,
                ValueError,
                ValidationError,
            ) as exc:
                recorder = getattr(self.draft_service, "record_interview_error", None)
                if callable(recorder):
                    code = getattr(exc, "code", "interview_error")
                    recorder(session_id, draft_id, revision, str(exc), code)
                raise

        from app.schemas.turn import TurnDraft, TurnDraftValidation

        try:
            draft = self.draft_service.lock_commit(session_id, draft_id, revision)
        except (KeyError, OSError, RuntimeError, TimeoutError, ValueError, ValidationError) as exc:
            recorder = getattr(self.draft_service, "record_interview_error", None)
            if callable(recorder):
                code = getattr(exc, "code", "interview_error")
                recorder(session_id, draft_id, revision, str(exc), code)
            raise
        guidance = list(draft.validation.guidance)
        if not guidance:
            guidance = ["Review the draft; validation and samples are not authoritative."]
        try:
            if draft.plan.steps:
                action_plan = adapt_draft_plan(draft.plan.model_dump(mode="json"))
                if self.action_economy is None:
                    raise TurnWorkflowError("Action economy service unavailable")
                try:
                    self.action_economy.prepare_plan(session_id, action_plan)
                except (AttributeError, TypeError):
                    self.action_economy.prepare_plan(action_plan, None)
                preflight = getattr(self.tool_service, "preflight", None)
                for step in draft.plan.steps:
                    step_data = step.model_dump(mode="json")
                    tool_name = step_data.get("tool")
                    if tool_name is None and (step.kind == "action" and step.action_id == "attack"):
                        tool_name = "attack"
                    if tool_name is not None:
                        if tool_name == "attack" and not step_data.get("target_id"):
                            raise TurnWorkflowError("Target not found")
                        if not callable(preflight):
                            raise TurnWorkflowError("Tool preflight unavailable")
                        preflight(
                            tool_name,
                            step_data.get("args") or "",
                            context={
                                "session_id": session_id,
                                "target_id": step_data.get("target_id"),
                                "target_ids": step_data.get("target_ids"),
                                "actor_id": draft.plan.actor_id,
                                "action_economy": self.action_economy,
                                "store": self.store,
                            },
                        )
            validation = TurnDraftValidation(valid=True, errors=[], guidance=guidance)
        except (KeyError, OSError, RuntimeError, TimeoutError, ValueError, ValidationError) as exc:
            validation = TurnDraftValidation(valid=False, errors=[str(exc)], guidance=guidance)
        return TurnDraftPreviewResp(
            draft=TurnDraft.model_validate(draft.model_dump(mode="json")),
            validation=validation,
            guidance=guidance,
            samples=[],
        )

    def cancel_draft(self, session_id: str, draft_id: str, revision: int):
        return self.draft_service.cancel_turn(session_id, draft_id, revision)

    def restart_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ):
        if self.store.get_session(session_id) is None:
            raise KeyError(session_id)
        return self.draft_service.restart_turn(session_id, draft_id, revision)

    def _display_narration(
        self,
        session_id: str,
        prompt: str,
        committed: dict[str, Any],
        outcomes: list[dict[str, Any]],
        encounter: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return display_narration(
            session_id,
            prompt,
            committed,
            outcomes,
            tool_service=self.tool_service,
            store=self.store,
            pipeline=self.pipeline,
            encounter=encounter,
        )

    def _actor_id(self, session_id: str) -> str:
        if callable(getattr(self.store, "get_encounter", None)):
            encounter = self.store.get_encounter(session_id)
            if isinstance(encounter, dict):
                actor_id = encounter.get("active_participant_id")
                if isinstance(actor_id, str) and actor_id:
                    return actor_id
        raise TurnWorkflowError("Actor not found")

    def _preflight(self, session_id: str, plan: ActionEconomyPlan) -> None:
        if self.action_economy is None:
            raise TurnWorkflowError("Action economy service unavailable")
        raw_encounter = None
        if callable(getattr(self.store, "get_encounter", None)):
            raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            encounter = None
        else:
            try:
                from app.models.encounter import EncounterState

                encounter = EncounterState.model_validate(raw_encounter)
            except ValidationError as exc:
                raise TurnWorkflowError(str(exc)) from exc
        try:
            self.action_economy.preview(plan, encounter)
        except ActionEconomyError as exc:
            raise TurnWorkflowError(str(exc)) from exc

    def _commit_step(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        pending_effect: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if self.action_economy is None:
            raise TurnWorkflowError("Action economy service unavailable")
        return self.action_economy.commit_step(
            session_id,
            plan,
            source="server",
            pending_effect=pending_effect,
        )

    def _remaining_encounter(self, session_id: str) -> dict[str, Any] | None:
        if not callable(getattr(self.store, "get_encounter", None)):
            return None
        encounter = self.store.get_encounter(session_id)
        return dict(encounter) if isinstance(encounter, dict) else None


__all__ = ["TurnWorkflowError", "TurnWorkflowService"]
