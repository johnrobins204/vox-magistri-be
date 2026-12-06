from __future__ import annotations

import random
from datetime import date, datetime
from typing import Any
from uuid import uuid4

from pydantic import ValidationError

from app.intelligence.adjudication import assemble_adjudication_state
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
from app.services.world_mining import mine_reply
from app.type_defs import MessageKind

logger = get_logger(__name__)


class TurnWorkflowError(ValueError):
    pass


class TurnWorkflowService:
    def __init__(
        self,
        tool_service,
        store,
        encounter_service,
        world_store=None,
        mention_stoplist=None,
        action_economy=None,
        draft_service=None,
        rng=None,
        pipeline=None,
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
                    return {
                        "action_result": action_result,
                        "narration": None,
                        "advanced": False,
                        "encounter": remaining,
                        "remaining_encounter": remaining,
                        "declaration_message_id": None,
                        "reply_message_id": None,
                        "status": "partial",
                        "outcomes": outcomes,
                        "completed_ids": completed_ids,
                        "rejected_ids": rejected_ids,
                    }
                except Exception as exc:
                    rejected_ids.append(step_id)
                    outcomes.append({"step_id": step_id, "status": "rejected", "reason": str(exc)})
                    remaining = self._remaining_encounter(session_id)
                    return {
                        "action_result": action_result,
                        "narration": None,
                        "advanced": False,
                        "encounter": remaining,
                        "remaining_encounter": remaining,
                        "declaration_message_id": None,
                        "reply_message_id": None,
                        "status": "partial",
                        "outcomes": outcomes,
                        "completed_ids": completed_ids,
                        "rejected_ids": rejected_ids,
                    }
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

        return {
            "action_result": action_result,
            "narration": narration,
            "advanced": advanced,
            "encounter": encounter,
            "remaining_encounter": encounter,
            "declaration_message_id": declaration_message_id,
            "reply_message_id": reply_message_id,
            "status": "success",
            "outcomes": outcomes,
            "completed_ids": completed_ids,
            "rejected_ids": [],
        }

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
                except Exception as exc:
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
        prepared_turn = {
            "draft_id": request.draft_id,
            "revision": request.revision,
            "identity": identity,
            "prompt": live.get("prompt") or "",
            "plan": plan_data,
            "outcomes": outcomes,
            "tool_results": tool_results,
            "pending_effects": pending_effects,
        }

        commit_kwargs: dict[str, Any] = {
            "draft_id": request.draft_id,
            "revision": request.revision,
            "identity": identity,
            "prepared_turn": prepared_turn,
        }
        if character_value is not None:
            commit_kwargs["character"] = character_value
        if encounter_value is not None:
            commit_kwargs["encounter"] = encounter_value
        if economy_value is not None:
            commit_kwargs["economy"] = economy_value
        if audit is not None:
            commit_kwargs["audit"] = audit

        for tool_result in tool_results:
            result = tool_result.get("result")
            if not isinstance(result, dict):
                continue
            meta = result.get("meta")
            if not isinstance(meta, dict):
                continue
            pending = meta.get("pending_effect")
            if not isinstance(pending, dict):
                continue
            tool_result["result"] = {
                **result,
                "meta": {
                    **meta,
                    "committed": True,
                    "committed_effect": pending,
                    "pending_effect": None,
                },
            }
        for outcome in outcomes:
            result = outcome.get("result")
            if not isinstance(result, dict) or not isinstance(result.get("meta"), dict):
                continue
            pending = result["meta"].get("pending_effect")
            if isinstance(pending, dict):
                outcome["result"] = {
                    **result,
                    "meta": {
                        **result["meta"],
                        "committed": True,
                        "committed_effect": pending,
                        "pending_effect": None,
                    },
                }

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
        except Exception as exc:
            raise TurnWorkflowError(str(exc)) from exc
        if isinstance(committed, dict) and "identity" not in committed:
            committed["identity"] = identity

        composed_text = str(live.get("prompt") or "")
        if declaration is not None:
            if isinstance(declaration, dict):
                dialogue = declaration.get("dialogue_text")
            else:
                dialogue = declaration.dialogue_text
            if isinstance(dialogue, str) and dialogue:
                composed_text = "\n".join(part for part in (composed_text, dialogue) if part)
        if tool_results:
            tool_text = " ".join(
                str(item.get("result", {}).get("text") or "")
                for item in tool_results
                if isinstance(item.get("result"), dict)
            )
            if tool_text:
                composed_text = "\n".join(part for part in (composed_text, tool_text) if part)

        declaration_message_id = str(uuid4())
        reply_message_id = str(uuid4())
        try:
            self.store.create_message(
                session_id,
                declaration_message_id,
                {
                    "role": "user",
                    "content": composed_text,
                    "meta": {
                        "kind": MessageKind.NARRATIVE.value,
                        "turn_identity": committed["identity"],
                    },
                },
                status="completed",
            )
            narration = self._display_narration(
                session_id,
                composed_text,
                committed,
                outcomes,
                encounter=encounter_value,
            )
        except Exception as exc:
            display_error = str(exc)
            display_error = self._record_display_failure(
                session_id,
                committed["identity"],
                display_error,
                declaration_message_id=declaration_message_id,
            )
            return {
                "action_result": {"text": " ".join(outcome["step_id"] for outcome in outcomes)},
                "narration": None,
                "advanced": False,
                "encounter": encounter_value,
                "remaining_encounter": encounter_value,
                "declaration_message_id": declaration_message_id,
                "reply_message_id": None,
                "status": "display_failed",
                "display_error": display_error,
                "retryable": True,
                "committed": True,
                "committed_turn": committed,
                "outcomes": outcomes,
                "action_evidence": outcomes,
                "completed_ids": [outcome["step_id"] for outcome in outcomes],
                "rejected_ids": [],
            }

        narration_meta = dict(narration.get("meta") or {})
        narration_meta.update(
            {
                "kind": MessageKind.NARRATIVE.value,
                "reply_to": declaration_message_id,
                "turn_identity": committed["identity"],
            }
        )
        narration = {**narration, "meta": narration_meta}
        try:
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
        except Exception as exc:
            display_error = str(exc)
            display_error = self._record_display_failure(
                session_id,
                committed["identity"],
                display_error,
                declaration_message_id=declaration_message_id,
            )
            return {
                "action_result": {"text": " ".join(outcome["step_id"] for outcome in outcomes)},
                "narration": narration,
                "advanced": False,
                "encounter": encounter_value,
                "remaining_encounter": encounter_value,
                "declaration_message_id": declaration_message_id,
                "reply_message_id": None,
                "status": "display_failed",
                "display_error": display_error,
                "retryable": True,
                "committed": True,
                "committed_turn": committed,
                "outcomes": outcomes,
                "action_evidence": outcomes,
                "completed_ids": [outcome["step_id"] for outcome in outcomes],
                "rejected_ids": [],
            }
        try:
            self._save_display_state(
                session_id,
                committed["identity"],
                status="success",
                narration=narration.get("text"),
                declaration_message_id=declaration_message_id,
                reply_message_id=reply_message_id,
            )
        except Exception as exc:
            display_error = self._record_display_failure(
                session_id,
                committed["identity"],
                f"display state persistence failed: {exc}",
                declaration_message_id=declaration_message_id,
            )
            return {
                "action_result": {"text": " ".join(outcome["step_id"] for outcome in outcomes)},
                "narration": narration,
                "advanced": False,
                "encounter": encounter_value,
                "remaining_encounter": encounter_value,
                "declaration_message_id": declaration_message_id,
                "reply_message_id": reply_message_id,
                "status": "display_failed",
                "display_error": display_error,
                "retryable": True,
                "committed": True,
                "committed_turn": committed,
                "outcomes": outcomes,
                "action_evidence": outcomes,
                "completed_ids": [outcome["step_id"] for outcome in outcomes],
                "rejected_ids": [],
            }

        return {
            "action_result": {"text": " ".join(outcome["step_id"] for outcome in outcomes)},
            "narration": narration,
            "advanced": bool(
                any(
                    (step.get("kind") == "end-turn" if isinstance(step, dict) else False)
                    for step in steps
                )
            ),
            "encounter": encounter_value,
            "remaining_encounter": encounter_value,
            "declaration_message_id": declaration_message_id,
            "reply_message_id": reply_message_id,
            "status": "success",
            "display_error": None,
            "retryable": False,
            "committed": True,
            "committed_turn": committed,
            "outcomes": outcomes,
            "action_evidence": outcomes,
            "completed_ids": [outcome["step_id"] for outcome in outcomes],
            "rejected_ids": [],
        }

    def retry_committed_display(
        self,
        session_id: str,
        turn_identity: str,
    ) -> dict[str, Any]:
        get_committed = getattr(self.store, "get_committed_turn", None)
        if not callable(get_committed):
            raise TurnWorkflowError("Committed turn store unavailable")
        committed = get_committed(session_id, turn_identity)
        if committed is None:
            raise TurnWorkflowError(
                f"committed_turn_not_found: session={session_id} turn={turn_identity}"
            )

        identity = str(committed["identity"])
        turn = committed.get("turn")
        if not isinstance(turn, dict):
            raise TurnWorkflowError("Committed turn is invalid")

        get_display = getattr(self.store, "get_committed_turn_display", None)
        display = get_display(session_id, identity) if callable(get_display) else None
        if display is not None and display.get("status") == "success":
            return self._committed_display_result(
                committed,
                status="success",
                narration={"text": display.get("narration") or "", "meta": {}},
                declaration_message_id=display.get("declaration_message_id"),
                reply_message_id=display.get("reply_message_id"),
            )

        messages = (
            self.store.list_messages(session_id)
            if callable(getattr(self.store, "list_messages", None))
            else []
        )
        declaration_message = next(
            (
                message
                for message in messages
                if message.get("role") == "user"
                and (message.get("meta") or {}).get("turn_identity") == identity
            ),
            None,
        )
        if declaration_message is None and display is not None:
            declaration_id = display.get("declaration_message_id")
            get_message = getattr(self.store, "get_message", None)
            if declaration_id and callable(get_message):
                declaration_message = get_message(session_id, declaration_id)

        declaration_message_id = (
            str(declaration_message["id"]) if declaration_message is not None else None
        )
        reply_message = next(
            (
                message
                for message in messages
                if message.get("role") == "assistant"
                and (
                    (message.get("meta") or {}).get("turn_identity") == identity
                    or (
                        declaration_message_id is not None
                        and (message.get("meta") or {}).get("reply_to") == declaration_message_id
                    )
                )
            ),
            None,
        )
        if reply_message is not None:
            narration = {
                "text": str(reply_message.get("content") or ""),
                "meta": dict(reply_message.get("meta") or {}),
            }
            reply_message_id = str(reply_message["id"])
            try:
                self._save_display_state(
                    session_id,
                    identity,
                    status="success",
                    narration=narration["text"],
                    declaration_message_id=declaration_message_id,
                    reply_message_id=reply_message_id,
                )
            except Exception as exc:
                display_error = self._record_display_failure(
                    session_id,
                    identity,
                    f"display state persistence failed: {exc}",
                    declaration_message_id=declaration_message_id,
                )
                return self._committed_display_result(
                    committed,
                    status="display_failed",
                    narration=narration,
                    declaration_message_id=declaration_message_id,
                    reply_message_id=reply_message_id,
                    display_error=display_error,
                )
            return self._committed_display_result(
                committed,
                status="success",
                narration=narration,
                declaration_message_id=declaration_message_id,
                reply_message_id=reply_message_id,
            )

        composed_text = self._committed_display_text(turn)
        if declaration_message_id is None:
            declaration_message_id = str(uuid4())
            try:
                self.store.create_message(
                    session_id,
                    declaration_message_id,
                    {
                        "role": "user",
                        "content": composed_text,
                        "meta": {
                            "kind": MessageKind.NARRATIVE.value,
                            "turn_identity": identity,
                        },
                    },
                    status="completed",
                )
            except Exception as exc:
                display_error = self._record_display_failure(
                    session_id,
                    identity,
                    str(exc),
                )
                return self._committed_display_result(
                    committed,
                    status="display_failed",
                    display_error=display_error,
                )

        try:
            narration = self._display_narration(
                session_id,
                composed_text,
                committed,
                (turn.get("outcomes") if isinstance(turn.get("outcomes"), list) else []),
            )
            if not isinstance(narration, dict) or not isinstance(narration.get("text"), str):
                raise ValueError("Narration returned invalid output")
        except Exception as exc:
            display_error = self._record_display_failure(
                session_id,
                identity,
                str(exc),
                declaration_message_id=declaration_message_id,
            )
            return self._committed_display_result(
                committed,
                status="display_failed",
                declaration_message_id=declaration_message_id,
                display_error=display_error,
            )

        reply_message_id = str(uuid4())
        narration_meta = dict(narration.get("meta") or {})
        narration_meta.update(
            {
                "kind": MessageKind.NARRATIVE.value,
                "reply_to": declaration_message_id,
                "turn_identity": identity,
            }
        )
        narration = {**narration, "meta": narration_meta}
        try:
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
        except Exception as exc:
            display_error = self._record_display_failure(
                session_id,
                identity,
                str(exc),
                declaration_message_id=declaration_message_id,
            )
            return self._committed_display_result(
                committed,
                status="display_failed",
                narration=narration,
                declaration_message_id=declaration_message_id,
                display_error=display_error,
            )

        stored_narration = {**narration, "meta": narration_meta}
        try:
            self._save_display_state(
                session_id,
                identity,
                status="success",
                narration=narration["text"],
                declaration_message_id=declaration_message_id,
                reply_message_id=reply_message_id,
            )
        except Exception as exc:
            display_error = self._record_display_failure(
                session_id,
                identity,
                f"display state persistence failed: {exc}",
                declaration_message_id=declaration_message_id,
            )
            return self._committed_display_result(
                committed,
                status="display_failed",
                narration=stored_narration,
                declaration_message_id=declaration_message_id,
                reply_message_id=reply_message_id,
                display_error=display_error,
            )

        return self._committed_display_result(
            committed,
            status="success",
            narration=stored_narration,
            declaration_message_id=declaration_message_id,
            reply_message_id=reply_message_id,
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
        from app.schemas.turn import TurnDraft, TurnDraftValidation

        draft = self.draft_service.lock_commit(session_id, draft_id, revision)
        guidance = list(draft.validation.guidance)
        try:
            if draft.plan.steps:
                action_plan = adapt_draft_plan(draft.plan.model_dump(mode="json"))
                if self.action_economy is None:
                    raise TurnWorkflowError("Action economy service unavailable")
                self.action_economy.prepare_plan(session_id, action_plan)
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
            validation = TurnDraftValidation(
                valid=True,
                errors=[],
                guidance=guidance,
            )
        except Exception as exc:
            validation = TurnDraftValidation(
                valid=False,
                errors=[str(exc)],
                guidance=guidance,
            )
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

    @staticmethod
    def _json_snapshot(value: Any) -> Any:
        if isinstance(value, datetime | date):
            return value.isoformat()
        if isinstance(value, dict):
            return {
                str(key): TurnWorkflowService._json_snapshot(item) for key, item in value.items()
            }
        if isinstance(value, list | tuple):
            return [TurnWorkflowService._json_snapshot(item) for item in value]
        if value is None or isinstance(value, str | int | float | bool):
            return value
        if hasattr(value, "model_dump"):
            return TurnWorkflowService._json_snapshot(value.model_dump(mode="json"))
        return str(value)

    def _display_narration(
        self,
        session_id: str,
        prompt: str,
        committed: dict[str, Any],
        outcomes: list[dict[str, Any]],
        encounter: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if self.pipeline is None:
            return self.tool_service.invoke(
                "narrate",
                prompt,
                context={"session_id": session_id},
            )
        modules = getattr(self.tool_service, "_modules", None)
        registry = getattr(self.tool_service, "_registry", None)
        if (
            isinstance(modules, dict)
            and isinstance(registry, dict)
            and "narrate" in registry
            and modules.get("narrate") is None
        ):
            return self.tool_service.invoke(
                "narrate",
                prompt,
                context={"session_id": session_id},
            )

        encounter_value = encounter
        if encounter_value is None:
            get_encounter = getattr(self.store, "get_encounter", None)
            if callable(get_encounter):
                encounter_value = get_encounter(session_id)
        character_value = None
        get_character = getattr(self.store, "get_character", None)
        if callable(get_character):
            character_value = get_character(session_id)

        state = assemble_adjudication_state(
            prompt,
            self._json_snapshot(committed),
            self._json_snapshot(outcomes),
            self._json_snapshot(encounter_value),
            self._json_snapshot(character_value),
        )
        result = self.pipeline.run(state)

        if hasattr(result, "metadata"):
            metadata = dict(result.metadata)
        elif isinstance(result, dict):
            metadata = dict(result)
        else:
            metadata = {}

        narrator = getattr(result, "narrator", None)
        if narrator is not None:
            text = getattr(narrator, "narration", None)
        elif isinstance(result, dict):
            narrator_value = result.get("narrator")
            text = (
                narrator_value.get("narration")
                if isinstance(narrator_value, dict)
                else narrator_value
            )
        else:
            text = None
        if not isinstance(text, str) or not text:
            raise ValueError("Pipeline returned invalid narration")

        return {
            "text": text,
            "meta": metadata,
        }

    def _save_display_state(
        self,
        session_id: str,
        turn_identity: str,
        *,
        status: str,
        narration: str | None = None,
        display_error: str | None = None,
        retryable: bool = False,
        declaration_message_id: str | None = None,
        reply_message_id: str | None = None,
    ) -> None:
        save = getattr(self.store, "save_committed_turn_display", None)
        if not callable(save):
            error = RuntimeError("Committed turn display store unavailable")
            logger.error("turn.display_state_unavailable", extra={"turn_identity": turn_identity})
            raise error
        try:
            save(
                session_id,
                turn_identity,
                status=status,
                narration=narration,
                display_error=display_error,
                retryable=retryable,
                declaration_message_id=declaration_message_id,
                reply_message_id=reply_message_id,
            )
        except Exception:
            logger.exception(
                "turn.display_state_save_failed",
                extra={"session_id": session_id, "turn_identity": turn_identity, "status": status},
            )
            raise

    def _record_display_failure(
        self,
        session_id: str,
        turn_identity: str,
        display_error: str,
        *,
        declaration_message_id: str | None = None,
    ) -> str:
        error = display_error or "committed turn display failed"
        try:
            self._save_display_state(
                session_id,
                turn_identity,
                status="display_failed",
                display_error=error,
                retryable=True,
                declaration_message_id=declaration_message_id,
            )
        except Exception as exc:
            return f"{error}; display failure persistence failed: {exc}"
        return error

    @staticmethod
    def _committed_display_text(turn: dict[str, Any]) -> str:
        parts: list[str] = []
        prompt = turn.get("prompt")
        if isinstance(prompt, str) and prompt:
            parts.append(prompt)

        seen: list[str] = []

        def append_result_text(result: Any) -> None:
            if not isinstance(result, dict):
                return
            text = result.get("text")
            if isinstance(text, str) and text and text not in seen:
                seen.append(text)
                parts.append(text)

        tool_results = turn.get("tool_results")
        if isinstance(tool_results, list):
            for item in tool_results:
                if isinstance(item, dict):
                    append_result_text(item.get("result"))

        outcomes = turn.get("outcomes")
        if isinstance(outcomes, list):
            for outcome in outcomes:
                if isinstance(outcome, dict):
                    append_result_text(outcome.get("result"))

        return "\n".join(parts)

    @staticmethod
    def _committed_display_result(
        committed: dict[str, Any],
        *,
        status: str,
        narration: dict[str, Any] | None = None,
        declaration_message_id: str | None = None,
        reply_message_id: str | None = None,
        display_error: str | None = None,
    ) -> dict[str, Any]:
        turn = committed.get("turn")
        if not isinstance(turn, dict):
            turn = {}
        raw_outcomes = turn.get("outcomes")
        outcomes = list(raw_outcomes) if isinstance(raw_outcomes, list) else []
        steps = (turn.get("plan") or {}).get("steps") or []
        completed_ids = [
            str(outcome["step_id"])
            for outcome in outcomes
            if isinstance(outcome, dict)
            and outcome.get("status") == "completed"
            and outcome.get("step_id") is not None
        ]
        rejected_ids = [
            str(outcome["step_id"])
            for outcome in outcomes
            if isinstance(outcome, dict)
            and outcome.get("status") != "completed"
            and outcome.get("step_id") is not None
        ]
        return {
            "action_result": {"text": " ".join(outcome_id for outcome_id in completed_ids)},
            "narration": narration,
            "advanced": bool(
                any(isinstance(step, dict) and step.get("kind") == "end-turn" for step in steps)
            ),
            "encounter": None,
            "remaining_encounter": None,
            "declaration_message_id": declaration_message_id,
            "reply_message_id": reply_message_id,
            "status": status,
            "display_error": display_error,
            "retryable": status == "display_failed",
            "committed": True,
            "committed_turn": committed,
            "outcomes": outcomes,
            "action_evidence": outcomes,
            "completed_ids": completed_ids,
            "rejected_ids": rejected_ids,
        }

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
            except Exception as exc:
                raise TurnWorkflowError(str(exc)) from exc
        try:
            self.action_economy.preview(plan, encounter)
        except ActionEconomyError as exc:
            raise TurnWorkflowError(str(exc)) from exc
        except Exception as exc:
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
