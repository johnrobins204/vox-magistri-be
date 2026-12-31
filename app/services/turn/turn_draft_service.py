"""Store-authoritative lifecycle for player turn drafts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from uuid import uuid4

from pydantic import ValidationError

from app.schemas.action_economy import ActionEconomyPlan
from app.schemas.turn import (
    TurnDraft,
    TurnDraftPlan,
    TurnDraftPreviewResp,
    TurnDraftStartReq,
    TurnDraftValidation,
)
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.type_defs import (
    MessageKind,
    SessionStore,
    ToolServiceProtocol,
    TurnPlanGuideProtocol,
    TurnPreviewCollaboratorProtocol,
)


class TurnDraftConflictError(ValueError):
    def __init__(
        self,
        code: str,
        draft_id: str,
        revision: int | None = None,
        current_revision: int | None = None,
    ) -> None:
        self.code = code
        self.draft_id = draft_id
        self.revision = revision
        self.current_revision = current_revision
        super().__init__(
            f"{code}: draft={draft_id}"
            + (f" revision={revision}" if revision is not None else "")
            + (f" current_revision={current_revision}" if current_revision is not None else "")
        )


class TurnDraftServiceError(ValueError):
    pass


@dataclass(frozen=True)
class _InterviewEntry:
    role: str
    content: str
    interview: str
    authoritative: bool
    disposable: bool = False
    extra: dict[str, Any] | None = None


class TurnDraftService:
    def __init__(
        self,
        store: SessionStore,
        preview_collaborator: TurnPreviewCollaboratorProtocol | None = None,
        plan_guide: TurnPlanGuideProtocol | None = None,
        tool_service: ToolServiceProtocol | None = None,
        **_: Any,
    ) -> None:
        if store is None:
            raise ValueError("turn draft store is required")
        self.store = store
        self.preview_collaborator = preview_collaborator
        self.plan_guide = plan_guide
        self.tool_service = tool_service

    def start_turn(
        self,
        session_id: str | TurnDraftStartReq,
        prompt: str = "",
        plan: Any | None = None,
    ) -> TurnDraft:
        request = (
            session_id
            if isinstance(session_id, TurnDraftStartReq)
            else TurnDraftStartReq(session_id=session_id, prompt=prompt, plan=plan)
        )
        current = self.store.get_turn_draft(request.session_id)
        if current is not None and current.get("lifecycle") == "active":
            saved = TurnDraft.model_validate(current)
            self._record_start_interview(saved)
            return saved

        # Starting a turn is conversational-first. No model-generated
        # mechanical plan is required to create an editable draft.
        initial_plan = request.plan if request.plan is not None else TurnDraftPlan()
        normalized_plan, validation = self._check_plan(
            request.session_id, request.prompt, initial_plan, []
        )
        draft = TurnDraft(
            draft_id=str(uuid4()),
            session_id=request.session_id,
            revision=1,
            lifecycle="active",
            prompt=request.prompt,
            plan=normalized_plan or {},
            validation=validation,
        )
        persisted = self._call(
            "start_turn_draft",
            request.session_id,
            draft.model_dump(mode="json"),
        )
        saved = TurnDraft.model_validate(persisted)
        self._record_start_interview(saved)
        return saved

    def _check_plan(
        self,
        session_id: str,
        prompt: str,
        plan: Any,
        guidance: list[str],
    ) -> tuple[Any, TurnDraftValidation]:
        validation = self._validate(prompt, plan)
        if plan is None:
            return plan, validation
        normalized_plan = plan
        try:
            normalized = TurnDraftPlan.model_validate(plan)
            normalized_plan = normalized
            if normalized.steps and validation.valid and self.preview_collaborator is not None:
                action_plan = ActionEconomyPlan.model_validate(normalized.model_dump(mode="json"))
                self.preview_collaborator.prepare_plan(session_id, action_plan)
        except (ActionEconomyError, ValidationError, ValueError) as exc:
            validation = TurnDraftValidation(
                valid=False,
                errors=[str(exc)],
                guidance=guidance or validation.guidance,
            )
            if isinstance(exc, ValidationError):
                normalized_plan = {}
        return normalized_plan, validation

    def resume_turn(self, session_id: str, draft_id: str | None = None) -> TurnDraft:
        try:
            current = self.store.get_turn_draft(session_id, draft_id)
        except KeyError as exc:
            raise TurnDraftConflictError("draft_not_found", draft_id or "") from exc
        if current is None or current.get("lifecycle") != "active":
            return self.start_turn(session_id)
        return TurnDraft.model_validate(current)

    def update_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        prompt: str | None = None,
        plan: Any | None = None,
    ) -> TurnDraft:
        validation = None
        if prompt is not None or plan is not None:
            current = self._load(session_id, draft_id, revision)
            validation = self._validate(
                current.prompt if prompt is None else prompt,
                current.plan if plan is None else plan,
            )
        persisted = self._draft_call(
            "update_turn_draft",
            session_id,
            draft_id,
            revision,
            prompt=prompt,
            plan=plan,
            validation=validation,
        )
        saved = TurnDraft.model_validate(persisted)
        if prompt is not None or plan is not None:
            self._record_interview(
                session_id,
                draft_id,
                saved.revision,
                _InterviewEntry(
                    role="user",
                    content=saved.prompt,
                    interview="clarification",
                    authoritative=False,
                ),
            )
            self._record_guidance(session_id, saved)
        return saved

    def update_turn(self, *args: Any, **kwargs: Any) -> TurnDraft:
        return self.update_draft(*args, **kwargs)

    def preview(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        collaborator: TurnPreviewCollaboratorProtocol | None = None,
    ) -> TurnDraftPreviewResp:
        try:
            draft = self._load(session_id, draft_id, revision)
        except (TurnDraftConflictError, TurnDraftServiceError) as exc:
            self.record_interview_error(
                session_id,
                draft_id,
                revision,
                str(exc),
                exc.code if hasattr(exc, "code") else "interview_error",
            )
            raise
        guidance = list(draft.validation.guidance)
        if not guidance:
            guidance = ["Review the draft; validation and samples are not authoritative."]
        mechanics = None
        try:
            prepared = self._preview_whole_plan(session_id, draft)
            mechanics = self._mechanics_projection(draft, prepared)
        except (
            Exception  # noqa: BLE001  # Preview collaborators return one validation contract.
        ) as exc:
            message = str(exc)
            validation = TurnDraftValidation(
                valid=False,
                errors=[message],
                guidance=guidance,
            )
            self.record_interview_error(
                session_id,
                draft_id,
                draft.revision,
                message,
                "validation_error",
            )
            return TurnDraftPreviewResp(
                draft=draft.model_copy(deep=True),
                validation=validation,
                guidance=guidance,
                samples=[],
            )
        samples: list[dict[str, Any]] = []
        if draft.plan.steps:
            samples = [
                {
                    "label": "Disposable preview sample",
                    "authoritative": False,
                    "disposable": True,
                }
            ]
        self._ensure_locked_request(draft)
        self._record_guidance(session_id, draft)
        if not draft.validation.valid:
            for error in draft.validation.errors:
                self.record_interview_error(
                    session_id,
                    draft_id,
                    draft.revision,
                    error,
                    "validation_error",
                )
        for index, sample in enumerate(samples):
            self._record_interview(
                session_id,
                draft_id,
                draft.revision,
                _InterviewEntry(
                    role="assistant",
                    content=str(sample["label"]),
                    interview="sample",
                    authoritative=False,
                    disposable=True,
                    extra={"sample_index": index},
                ),
            )
        response = TurnDraftPreviewResp(
            draft=draft.model_copy(deep=True),
            validation=draft.validation.model_copy(deep=True),
            guidance=guidance,
            samples=samples,
            mechanics=mechanics,
        )
        return response

    def preview_turn(self, *args: Any, **kwargs: Any) -> TurnDraftPreviewResp:
        return self.preview(*args, **kwargs)

    def _record_start_interview(self, draft: TurnDraft) -> None:
        self._record_interview(
            draft.session_id,
            draft.draft_id,
            draft.revision,
            _InterviewEntry(
                role="user",
                content=draft.prompt,
                interview="declaration",
                authoritative=False,
            ),
        )
        self._record_guidance(draft.session_id, draft)
        if not draft.validation.valid:
            for error in draft.validation.errors:
                self.record_interview_error(
                    draft.session_id,
                    draft.draft_id,
                    draft.revision,
                    error,
                    "validation_error",
                )

    def _ensure_locked_request(self, draft: TurnDraft) -> None:
        self._record_interview(
            draft.session_id,
            draft.draft_id,
            draft.revision,
            _InterviewEntry(
                role="user",
                content=draft.prompt,
                interview="declaration",
                authoritative=False,
            ),
        )

    def _record_guidance(self, session_id: str, draft: TurnDraft) -> None:
        guidance = list(draft.validation.guidance)
        if not guidance:
            guidance = ["Review the draft; validation and samples are not authoritative."]
        content = "Guidance: " + " ".join(guidance)
        self._record_interview(
            session_id,
            draft.draft_id,
            draft.revision,
            _InterviewEntry(
                role="assistant",
                content=content,
                interview="guidance",
                authoritative=False,
            ),
        )

    def record_interview_error(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        message: str,
        code: str = "interview_error",
    ) -> None:
        self._record_interview(
            session_id,
            draft_id,
            revision,
            _InterviewEntry(
                role="assistant",
                content=f"{code}: {message}",
                interview="error",
                authoritative=False,
                extra={"error_code": code},
            ),
        )

    def _record_interview(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        entry: _InterviewEntry,
    ) -> None:
        key = f"{draft_id}:{revision}:{entry.interview}:{entry.extra.get('sample_index', '') if entry.extra else ''}"
        rows = [
            row
            for row in self.store.list_messages(session_id)
            if row.get("meta", {}).get("draft_id") == draft_id
        ]
        if any(
            row["meta"].get("draft_revision") == revision
            and row["meta"].get("interview_key") == key
            for row in rows
        ):
            return

        meta: dict[str, Any] = {
            "kind": MessageKind.ADMIN.value,
            "draft_id": draft_id,
            "draft_revision": revision,
            "turn_interview": entry.interview,
            "interview_key": key,
            "authoritative": entry.authoritative,
        }
        self._add_optional_meta(meta, entry, rows)
        self.store.create_message(
            session_id,
            str(uuid4()),
            {"role": entry.role, "content": entry.content, "meta": meta},
            status="completed",
        )

    @staticmethod
    def _add_optional_meta(
        meta: dict[str, Any],
        entry: _InterviewEntry,
        rows: list[Any],
    ) -> None:
        if entry.disposable:
            meta["disposable"] = True
        for row in rows:
            if row["meta"].get("turn_interview") == "declaration":
                meta["reply_to"] = row["id"]
                break
        if entry.extra:
            meta.update(entry.extra)

    def cancel_turn(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> TurnDraft:
        persisted = self._draft_call("cancel_turn_draft", session_id, draft_id, revision)
        return TurnDraft.model_validate(persisted)

    def restart_turn(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> TurnDraft:
        current = self.store.get_turn_draft(session_id)
        if current is None or current.get("draft_id") != draft_id:
            raise TurnDraftConflictError(
                "draft_not_found",
                draft_id,
                current.get("revision") if current else None,
            )
        if current is None or current.get("revision") != revision:
            raise TurnDraftConflictError(
                "stale_revision",
                draft_id or "",
                revision,
                current.get("revision") if current else None,
            )
        if current is not None and current.get("lifecycle") == "active":
            self._draft_call(
                "cancel_turn_draft",
                session_id,
                current["draft_id"],
                current["revision"],
            )
        return self.start_turn(session_id)

    def lock_commit(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> TurnDraft:
        draft = self._load(session_id, draft_id, revision)
        if not draft.validation.valid:
            raise TurnDraftServiceError("Draft validation failed")
        if not draft.plan.steps:
            raise TurnDraftServiceError(
                "Draft plan is empty; add at least one step before committing."
            )
        return draft.model_copy(deep=True)

    def _load(self, session_id: str, draft_id: str, revision: int) -> TurnDraft:
        try:
            value = self.store.get_turn_draft(session_id, draft_id)
        except KeyError as exc:
            raise TurnDraftConflictError("draft_not_found", draft_id, revision) from exc
        if value is None:
            raise TurnDraftConflictError("draft_not_found", draft_id, revision)
        draft = TurnDraft.model_validate(value)
        if draft.lifecycle != "active":
            raise TurnDraftConflictError("draft_not_active", draft_id, revision, draft.revision)
        if draft.revision != revision:
            raise TurnDraftConflictError("stale_revision", draft_id, revision, draft.revision)
        return draft

    def _draft_call(
        self,
        method_name: str,
        session_id: str,
        draft_id: str,
        revision: int,
        **kwargs: Any,
    ):
        try:
            return getattr(self.store, method_name)(session_id, draft_id, revision, **kwargs)
        except KeyError as exc:
            self.record_interview_error(session_id, draft_id, revision, str(exc), "draft_not_found")
            raise TurnDraftConflictError("draft_not_found", draft_id, revision) from exc
        except ValueError as exc:
            text = str(exc)
            code = "stale_revision" if "stale" in text.lower() else "draft_not_active"
            current = self.store.get_turn_draft(session_id)
            self.record_interview_error(
                session_id,
                draft_id,
                revision,
                str(exc),
                code,
            )
            raise TurnDraftConflictError(
                code,
                draft_id,
                revision,
                current.get("revision") if current else None,
            ) from exc

    def _call(self, method_name: str, *args: Any) -> Any:
        try:
            return getattr(self.store, method_name)(*args)
        except ValidationError as exc:
            raise TurnDraftServiceError(str(exc)) from exc

    @staticmethod
    def _validate(prompt: str, plan: Any) -> TurnDraftValidation:
        guidance: list[str] = []
        if not prompt.strip():
            guidance.append("Add a prompt before committing.")
        if plan is not None:
            guidance.append("The ordered plan is validated locally for preview.")
        errors = ["Add a prompt before committing."] if not prompt.strip() else []
        return TurnDraftValidation(valid=bool(prompt.strip()), errors=errors, guidance=guidance)

    @staticmethod
    def _action_plan(draft: TurnDraft):
        if not draft.plan.steps:
            return None
        return ActionEconomyPlan.model_validate(draft.plan.model_dump(mode="json"))

    def _preview_whole_plan(self, session_id: str, draft: TurnDraft) -> Any:
        if not draft.plan.steps:
            raise TurnDraftServiceError(
                "Step 1: whole plan is empty; add at least one editable step and retry preview."
            )
        action_plan = self._action_plan(draft)
        if action_plan is None:
            return

        prepared = None
        if self.preview_collaborator is not None:
            prepared = self.preview_collaborator.prepare_plan(session_id, action_plan)

        if self.tool_service is None:
            raise TurnDraftServiceError("Tool preflight unavailable")
        for index, step in enumerate(draft.plan.steps, start=1):
            self._preflight_step(session_id, draft, index, step)
        return prepared

    @staticmethod
    def _mechanics_projection(draft: TurnDraft, prepared: Any) -> dict[str, Any] | None:
        """Project copied, non-authoritative mechanics without exposing actor documents."""
        if prepared is None:
            return None

        encounter = getattr(prepared, "encounter", None)
        resolved_steps = getattr(prepared, "resolved_steps", None)
        if encounter is None or resolved_steps is None:
            return None

        actor_id = draft.plan.actor_id
        if not isinstance(actor_id, str) or not actor_id:
            return None

        actor_economies = getattr(encounter, "actor_economies", None)
        if not isinstance(actor_economies, dict):
            return None

        state = actor_economies.get(actor_id)
        if state is None:
            return None

        steps = []
        for index, step in enumerate(resolved_steps, start=1):
            steps.append(
                {
                    "index": index,
                    "kind": step.kind,
                    "definition_id": step.definition_id,
                    "activation": dict(step.activation),
                    "resource_cost": dict(step.resource_cost),
                    "target_ids": list(step.target_ids),
                }
            )

        return {
            "actor_id": actor_id,
            "authoritative": False,
            "steps": steps,
            "remaining": {
                "walk_feet": state.movement.walk_remaining,
                "action": state.finite.action_remaining,
                "bonus": state.finite.bonus_remaining,
                "reaction": state.finite.reaction_remaining,
            },
        }

    def _preflight_step(
        self,
        session_id: str,
        draft: TurnDraft,
        index: int,
        step: Any,
    ) -> None:
        step_data = step.model_dump(mode="json")
        tool_name = step_data.get("tool")
        if tool_name is None and step.kind == "action" and step.action_id == "attack":
            tool_name = "attack"
        if tool_name is None:
            return
        if tool_name == "attack" and not step_data.get("target_id"):
            raise TurnDraftServiceError(
                f"Step {index}: target not found; edit the step to add a target."
            )
        try:
            self.tool_service.preflight(
                tool_name,
                step_data.get("args") or "",
                context={
                    "session_id": session_id,
                    "target_id": step_data.get("target_id"),
                    "target_ids": step_data.get("target_ids"),
                    "actor_id": draft.plan.actor_id,
                    "action_economy": self.preview_collaborator,
                    "store": self.store,
                },
            )
        except Exception as exc:
            raise TurnDraftServiceError(
                f"Step {index}: {exc}; edit or remove this step and retry."
            ) from exc

    def _encounter(self, session_id: str):
        raw = self.store.get_encounter(session_id)
        if raw is None:
            raise TurnDraftServiceError("Encounter not found")
        from app.models.encounter import EncounterState

        return EncounterState.model_validate(raw)


__all__ = [
    "TurnDraftConflictError",
    "TurnDraftService",
    "TurnDraftServiceError",
]
