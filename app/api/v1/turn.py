from __future__ import annotations

import asyncio
import threading
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import Annotated, Any
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException

from app.deps import (
    get_inference_service,
    get_session_store,
    get_turn_draft_service,
    get_turn_interview_service,
    get_turn_workflow_service,
    get_world_store,
    require_local_token,
)
from app.schemas.turn import (
    OpeningNarrationResp,
    TurnCommitResultResp,
    TurnDraftOperationResp,
    TurnDraftPreviewResp,
    TurnInterviewHistoryResponse,
    TurnInterviewRequest,
    TurnInterviewResponse,
    TurnWorkflowAction,
)
from app.services.logger import get_logger
from app.services.opening_narration import build_opening_narration_prompt
from app.services.turn.turn_draft_service import (
    TurnDraftConflictError,
    TurnDraftServiceError,
)
from app.services.turn.turn_interview_service import (
    TurnInterviewError,
    TurnInterviewService,
)
from app.services.turn.turn_workflow_service import TurnWorkflowError
from app.type_defs import (
    InferenceRole,
    InferenceService,
    MessageKind,
    SessionStore,
    TurnDraftLifecycleProtocol,
    TurnWorkflowProtocol,
    WorldStore,
)

router = APIRouter(
    prefix="/api/v1/sessions/{session_id}",
    tags=["turn"],
    dependencies=[Depends(require_local_token)],
)
logger = get_logger(__name__)


@dataclass
class _OpeningLockEntry:
    lock: asyncio.Lock
    users: int = 0


_opening_locks: dict[str, _OpeningLockEntry] = {}
_opening_locks_guard = threading.Lock()


@asynccontextmanager
async def _opening_lock(session_id: str) -> AsyncIterator[None]:
    with _opening_locks_guard:
        entry = _opening_locks.get(session_id)
        if entry is None:
            entry = _OpeningLockEntry(asyncio.Lock())
            _opening_locks[session_id] = entry
        entry.users += 1

    acquired = False
    try:
        await entry.lock.acquire()
        acquired = True
        yield
    finally:
        if acquired:
            entry.lock.release()
        with _opening_locks_guard:
            entry.users -= 1
            if entry.users == 0 and _opening_locks.get(session_id) is entry:
                _opening_locks.pop(session_id)


def _raise_turn_error(exc: Exception) -> None:
    if isinstance(exc, TurnDraftConflictError):
        status_code = 404 if exc.code == "draft_not_found" else 409
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc
    if isinstance(exc, TurnDraftServiceError | TurnWorkflowError):
        text = str(exc)
        if "draft_not_found" in text or "committed_turn_not_found" in text:
            raise HTTPException(status_code=404, detail=text) from exc
        if "stale_revision" in text or "draft_not_active" in text:
            raise HTTPException(status_code=409, detail=text) from exc
        raise HTTPException(status_code=400, detail=text) from exc
    if isinstance(exc, KeyError):
        raise HTTPException(status_code=404, detail="Session not found") from exc
    raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/opening", response_model=OpeningNarrationResp)
async def open_session(
    session_id: str,
    store: Annotated[SessionStore, Depends(get_session_store)],
    inference: Annotated[InferenceService, Depends(get_inference_service)],
    world_store: Annotated[WorldStore | None, Depends(get_world_store)],
):
    async with _opening_lock(session_id):
        return await _open_session_locked(session_id, store, inference, world_store)


def _existing_opening_response(history: list[dict[str, Any]]) -> OpeningNarrationResp | None:
    for message in history:
        meta = message.get("meta") or {}
        if (
            message.get("role") == "assistant"
            and not meta.get("reply_to")
            and meta.get("kind") == MessageKind.NARRATIVE.value
        ):
            return OpeningNarrationResp(
                id=message["id"],
                role="assistant",
                content=str(message.get("content") or ""),
                status=message.get("status", "completed"),
                meta=meta,
            )
    if history:
        return OpeningNarrationResp(
            id="",
            role="assistant",
            content="",
            status="completed",
            meta={},
        )
    return None


def _load_opening_world_entities(
    session_id: str,
    store: SessionStore,
    world_store: WorldStore | None,
    selected_ids: list[str] | None,
) -> list[dict[str, Any]]:
    if selected_ids is None:
        list_entities = getattr(store, "list_entities", None)
        return (
            list_entities(session_id=session_id, status="canon") if callable(list_entities) else []
        )
    if world_store is None:
        return []
    try:
        current_rows = world_store.list_entities(session_id=session_id, status="canon")
    except Exception as exc:  # noqa: BLE001  # Opening narration remains available fail-soft.
        logger.warning(
            "opening.world_entities_unavailable",
            extra={"session_id": session_id, "error_type": type(exc).__name__},
        )
        current_rows = []
    by_id = {entity["id"]: entity for entity in current_rows}
    return [by_id[entity_id] for entity_id in selected_ids if entity_id in by_id]


async def _generate_opening_narration(inference: InferenceService, prompt: str) -> str:
    try:
        result = await asyncio.to_thread(
            inference.generate,
            prompt,
            role=InferenceRole.NARRATION,
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Inference request failed") from exc
    if not isinstance(result, str):
        raise HTTPException(status_code=502, detail="Inference returned invalid output")
    narration = result.strip()
    if not narration:
        raise HTTPException(status_code=502, detail="Inference returned invalid output")
    return narration


async def _open_session_locked(
    session_id: str,
    store: SessionStore,
    inference: InferenceService,
    world_store: WorldStore | None,
) -> OpeningNarrationResp:
    if inference is None:
        raise HTTPException(status_code=503, detail="Inference service unavailable")
    history = store.get_session(session_id)
    if history is None:
        raise HTTPException(status_code=404, detail="Session not found")

    existing = _existing_opening_response(history)
    if existing is not None:
        return existing

    character = store.get_character(session_id)
    setup = store.get_campaign_setup(session_id)
    campaign_prompt = setup["prompt"] if setup is not None else None
    selected_ids = setup["selected_entity_ids"] if setup is not None else None
    world_entities = _load_opening_world_entities(session_id, store, world_store, selected_ids)

    prompt = build_opening_narration_prompt(
        character or {},
        world_entities,
        campaign_prompt=campaign_prompt,
    )
    narration = await _generate_opening_narration(inference, prompt)

    message_id = str(uuid4())
    meta = {"kind": MessageKind.NARRATIVE.value}
    stored = store.create_message(
        session_id,
        message_id,
        {"role": "assistant", "content": narration, "meta": meta},
        status="completed",
    )
    return OpeningNarrationResp(
        id=stored["id"],
        role="assistant",
        content=narration,
        status="completed",
        meta=meta,
    )


@router.post(
    "/turn-workflow",
    response_model=TurnDraftOperationResp | TurnDraftPreviewResp | TurnCommitResultResp,
)
async def turn_workflow(
    session_id: str,
    action: TurnWorkflowAction,
    draft: Annotated[TurnDraftLifecycleProtocol, Depends(get_turn_draft_service)],
    workflow: Annotated[TurnWorkflowProtocol, Depends(get_turn_workflow_service)],
):
    try:
        discriminator = action.action

        if discriminator != "commit_turn" and draft is None:
            raise HTTPException(status_code=503, detail="Turn draft service unavailable")
        if discriminator == "commit_turn" and workflow is None:
            raise HTTPException(status_code=503, detail="Turn workflow service unavailable")

        if discriminator == "start_turn":
            draft_value = draft.start_turn(session_id, action.prompt, action.plan)
            return TurnDraftOperationResp(status="started", draft=draft_value)

        if discriminator == "update_draft":
            draft_value = draft.update_draft(
                session_id,
                action.draft_id,
                action.revision,
                prompt=action.prompt,
                plan=action.plan,
            )
            return TurnDraftOperationResp(status="updated", draft=draft_value)

        if discriminator == "preview_draft":
            return draft.preview(session_id, action.draft_id, action.revision)

        if discriminator == "cancel_turn":
            draft_value = draft.cancel_turn(session_id, action.draft_id, action.revision)
            return TurnDraftOperationResp(status="canceled", draft=draft_value)

        if discriminator == "restart_turn":
            draft_value = draft.restart_turn(session_id, action.draft_id, action.revision)
            return TurnDraftOperationResp(status="restarted", draft=draft_value)

        return workflow.commit_draft(session_id, action.draft_id, action.revision)
    except HTTPException:
        raise
    except (TurnDraftConflictError, TurnDraftServiceError, TurnWorkflowError, KeyError) as exc:
        _raise_turn_error(exc)


@router.post(
    "/turn-workflow/interview",
    response_model=TurnInterviewResponse,
)
async def interview_turn(
    session_id: str,
    request: TurnInterviewRequest,
    interview: Annotated[
        TurnInterviewService,
        Depends(get_turn_interview_service),
    ],
):
    """Ask the contextual DM interviewer without modifying game state."""
    try:
        return await asyncio.to_thread(
            interview.interview,
            session_id,
            request.draft_id,
            request.revision,
            request.request_id,
            request.message,
        )
    except TurnInterviewError as exc:
        text = str(exc)
        if text == "draft_not_found":
            raise HTTPException(status_code=404, detail=text) from exc
        if text in {
            "stale_revision",
            "draft_not_active",
            "interview_in_progress",
            "interview_failed_use_new_request_id",
            "request_id reused with different question",
        }:
            raise HTTPException(status_code=409, detail=text) from exc
        raise HTTPException(status_code=400, detail=text) from exc
    except Exception as exc:
        logger.exception("turn.interview.failed")
        raise HTTPException(
            status_code=503,
            detail="Turn interviewer unavailable",
        ) from exc


@router.get(
    "/turn-workflow/interview",
    response_model=TurnInterviewHistoryResponse,
)
async def get_turn_interview_history(
    session_id: str,
    draft_id: str,
    revision: int,
    interview: Annotated[
        TurnInterviewService,
        Depends(get_turn_interview_service),
    ],
):
    """Restore the bounded conversation for an active turn draft."""
    try:
        messages = interview.history(session_id, draft_id, revision)
        return TurnInterviewHistoryResponse(
            draft_id=draft_id,
            revision=revision,
            messages=messages,
        )
    except TurnInterviewError as exc:
        text = str(exc)
        if text == "draft_not_found":
            raise HTTPException(status_code=404, detail=text) from exc
        if text in {"stale_revision", "draft_not_active"}:
            raise HTTPException(status_code=409, detail=text) from exc
        raise HTTPException(status_code=400, detail=text) from exc
