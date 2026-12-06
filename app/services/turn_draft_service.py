"""Store-authoritative lifecycle for player turn drafts."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

from pydantic import ValidationError

from app.schemas.turn import (
    TurnDraft,
    TurnDraftPreviewResp,
    TurnDraftStartReq,
    TurnDraftValidation,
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


class TurnDraftService:
    def __init__(self, store: Any, preview_collaborator: Any = None, **_: Any) -> None:
        if store is None:
            raise ValueError("turn draft store is required")
        self.store = store
        self.preview_collaborator = preview_collaborator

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
        draft = TurnDraft(
            draft_id=str(uuid4()),
            session_id=request.session_id,
            revision=1,
            lifecycle="active",
            prompt=request.prompt,
            plan=request.plan or {},
            validation=self._validate(request.prompt, request.plan),
        )
        persisted = self._call(
            "start_turn_draft",
            request.session_id,
            draft.model_dump(mode="json"),
        )
        return TurnDraft.model_validate(persisted)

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
        return TurnDraft.model_validate(persisted)

    def update_turn(self, *args: Any, **kwargs: Any) -> TurnDraft:
        return self.update_draft(*args, **kwargs)

    def preview(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        collaborator: Any | None = None,
    ) -> TurnDraftPreviewResp:
        draft = self._load(session_id, draft_id, revision)
        source = collaborator if collaborator is not None else self.preview_collaborator
        guidance = list(draft.validation.guidance)
        samples: list[dict[str, Any]] = []
        if source is not None:
            method = getattr(source, "preview_draft", None)
            if callable(method):
                response = method(session_id, draft.draft_id, draft.revision)
                if isinstance(response, TurnDraftPreviewResp):
                    return response.model_copy(deep=True)
                if isinstance(response, dict):
                    return TurnDraftPreviewResp.model_validate(response)
            prepare = getattr(source, "prepare_plan", None)
            if callable(prepare):
                plan = self._action_plan(draft)
                if plan is not None:
                    try:
                        prepare(plan, self._encounter(session_id))
                    except Exception as exc:
                        raise TurnDraftServiceError(str(exc)) from exc
            guide = getattr(source, "guidance", None)
            if callable(guide):
                result = guide(draft)
                if isinstance(result, list):
                    guidance.extend(str(item) for item in result)
            sampler = getattr(source, "sample_roll", getattr(source, "roll_sample", None))
            if callable(sampler):
                sample = sampler()
                if isinstance(sample, dict):
                    samples.append({**sample, "authoritative": False})
        return TurnDraftPreviewResp(
            draft=draft.model_copy(deep=True),
            validation=draft.validation.model_copy(deep=True),
            guidance=guidance,
            samples=samples,
        )

    def preview_turn(self, *args: Any, **kwargs: Any) -> TurnDraftPreviewResp:
        return self.preview(*args, **kwargs)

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
            raise TurnDraftConflictError("draft_not_found", draft_id, revision) from exc
        except ValueError as exc:
            text = str(exc)
            code = "stale_revision" if "stale" in text.lower() else "draft_not_active"
            current = self.store.get_turn_draft(session_id)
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
        return TurnDraftValidation(valid=True, errors=[], guidance=guidance)

    @staticmethod
    def _action_plan(draft: TurnDraft):
        from app.schemas.action_economy import adapt_draft_plan

        if not draft.plan.steps:
            return None
        return adapt_draft_plan(draft.plan.model_dump(mode="json"))

    def _encounter(self, session_id: str):
        getter = getattr(self.store, "get_encounter", None)
        if not callable(getter):
            return None
        raw = getter(session_id)
        if raw is None:
            raise TurnDraftServiceError("Encounter not found")
        from app.models.encounter import EncounterState

        return EncounterState.model_validate(raw)


TurnDraftLifecycleService = TurnDraftService
TurnDraftError = TurnDraftServiceError

__all__ = [
    "TurnDraftConflictError",
    "TurnDraftError",
    "TurnDraftLifecycleService",
    "TurnDraftService",
    "TurnDraftServiceError",
]
