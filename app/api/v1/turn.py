import asyncio
import threading
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException

from app.deps import (
    get_inference_service,
    get_session_store,
    get_turn_workflow_service,
    get_world_store,
    require_local_token,
)
from app.schemas.turn import (
    OpeningNarrationResp,
    TurnCommitResultResp,
    TurnDraftOperationResp,
    TurnDraftPreviewResp,
    TurnWorkflowAction,
)
from app.services.opening_narration import build_opening_narration_prompt
from app.services.turn_draft_service import TurnDraftConflictError, TurnDraftServiceError
from app.services.turn_workflow_service import TurnWorkflowError
from app.type_defs import InferenceService, MessageKind, SessionStore, WorldStore

router = APIRouter(
    prefix="/api/v1/sessions/{session_id}",
    tags=["turn"],
    dependencies=[Depends(require_local_token)],
)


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


def _turn_service_or_503():
    service = get_turn_workflow_service()
    if service is None:
        raise HTTPException(status_code=503, detail="Turn workflow service unavailable")
    return service


@router.post("/opening", response_model=OpeningNarrationResp)
async def open_session(
    session_id: str,
    store: Annotated[SessionStore, Depends(get_session_store)],
    inference: Annotated[InferenceService, Depends(get_inference_service)],
    world_store: Annotated[WorldStore | None, Depends(get_world_store)],
):
    async with _opening_lock(session_id):
        return await _open_session_locked(session_id, store, inference, world_store)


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

    character = store.get_character(session_id)
    setup = store.get_campaign_setup(session_id)
    if setup is None:
        campaign_prompt = None
        selected_ids = None
    else:
        campaign_prompt = setup["prompt"]
        selected_ids = setup["selected_entity_ids"]

    if selected_ids is None:
        list_entities = getattr(store, "list_entities", None)
        world_entities = (
            list_entities(session_id=session_id, status="canon") if callable(list_entities) else []
        )
    elif world_store is not None:
        try:
            current_rows = world_store.list_entities(session_id=session_id, status="canon")
        except Exception:
            current_rows = []
        by_id = {entity["id"]: entity for entity in current_rows}
        world_entities = [by_id[entity_id] for entity_id in selected_ids if entity_id in by_id]
    else:
        world_entities = []

    prompt = build_opening_narration_prompt(
        character or {},
        world_entities,
        campaign_prompt=campaign_prompt,
    )
    try:
        result = await asyncio.to_thread(inference.generate, prompt)
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Inference request failed") from exc
    if not isinstance(result, str):
        raise HTTPException(status_code=502, detail="Inference returned invalid output")
    narration = result.strip()
    if not narration:
        raise HTTPException(status_code=502, detail="Inference returned invalid output")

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


@router.post(
    "/turn-workflow",
    response_model=TurnDraftOperationResp | TurnDraftPreviewResp | TurnCommitResultResp,
)
async def turn_workflow(
    session_id: str,
    action: TurnWorkflowAction,
):
    try:
        workflow = _turn_service_or_503()
        discriminator = action.action

        if discriminator == "start_turn":
            start = getattr(workflow, "start_draft", None)
            if not callable(start):
                from app.deps import get_turn_draft_service

                draft = get_turn_draft_service()
                if draft is None:
                    raise HTTPException(status_code=503, detail="Turn draft service unavailable")
                draft_value = draft.start_turn(session_id, action.prompt, action.plan)
            else:
                draft_value = start(session_id, action.prompt, action.plan)
            return TurnDraftOperationResp(status="started", draft=draft_value)

        if discriminator == "update_draft":
            update = getattr(workflow, "update_draft", None)
            if not callable(update):
                raise HTTPException(status_code=503, detail="Turn draft service unavailable")
            draft_value = update(
                session_id,
                action.draft_id,
                action.revision,
                action.prompt,
                action.plan,
            )
            return TurnDraftOperationResp(status="updated", draft=draft_value)

        if discriminator == "preview_draft":
            preview = getattr(workflow, "preview_draft", None)
            if not callable(preview):
                raise HTTPException(status_code=503, detail="Turn draft service unavailable")
            return preview(session_id, action.draft_id, action.revision)

        if discriminator == "cancel_turn":
            cancel = getattr(workflow, "cancel_draft", None)
            if not callable(cancel):
                raise HTTPException(status_code=503, detail="Turn draft service unavailable")
            draft_value = cancel(session_id, action.draft_id, action.revision)
            return TurnDraftOperationResp(status="canceled", draft=draft_value)

        if discriminator == "restart_turn":
            restart = getattr(workflow, "restart_draft", None)
            if not callable(restart):
                raise HTTPException(status_code=503, detail="Turn draft service unavailable")
            draft_value = restart(session_id, action.draft_id, action.revision)
            return TurnDraftOperationResp(status="restarted", draft=draft_value)

        commit = getattr(workflow, "commit_draft", None)
        if not callable(commit):
            raise HTTPException(status_code=503, detail="Turn draft service unavailable")
        return commit(session_id, action.draft_id, action.revision)
    except HTTPException:
        raise
    except Exception as exc:
        _raise_turn_error(exc)
