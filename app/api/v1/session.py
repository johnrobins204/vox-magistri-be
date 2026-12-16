# app/api/v1/session.py (top imports)
import json
from typing import Annotated, Any
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Response, status
from fastapi.responses import JSONResponse, StreamingResponse

from app.deps import (
    get_inference_service,
    get_session_store,
    get_world_store,
    require_local_token,
)
from app.schemas.v1 import (
    MessageCancelResp,
    MessageCreateReq,
    MessageListResp,
    MessageQueueFullResp,
    MessageResp,
    MessageStatusResp,
    MessageSubmitResp,
    MessageUpdateReq,
    SessionCreateReq,
    SessionCreateResp,
)
from app.services.campaign_setup import resolve_campaign_entities
from app.services.logger import get_logger
from app.services.messages import (
    MAX_INPUT_CHARS,
    CorrectionError,
    correct_message,
    regenerate_reply,
    submit_user_message,
)
from app.type_defs import InferenceService, SessionStore, WorldStore

router = APIRouter(prefix="/api/v1", tags=["sessions"])
logger = get_logger(__name__)


# Configurable limits (tweak in config.py later)
MAX_INPUT_TOKENS = 1024
MAX_QUEUE_RETRY_AFTER = 5  # seconds

router = APIRouter(prefix="/api/v1", tags=["sessions"])


@router.post(
    "/sessions",
    response_model=SessionCreateResp,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_local_token)],
)
async def create_session(
    response: Response,
    store: Annotated[Any, Depends(get_session_store)],
    world_store: Annotated[WorldStore | None, Depends(get_world_store)],
    req: SessionCreateReq | None = None,
):
    character = (
        req.character.model_dump(mode="json")
        if req is not None and req.character is not None
        else None
    )
    campaign_setup = (
        req.campaign_setup.model_dump()
        if req is not None and req.campaign_setup is not None
        else None
    )

    if campaign_setup is not None:
        if world_store is None:
            raise HTTPException(status_code=503, detail="World store unavailable")
        try:
            resolve_campaign_entities(
                world_store,
                campaign_setup["selected_entity_ids"],
            )
        except (KeyError, ValueError) as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    session_id = str(uuid4())
    try:
        store.create_session(
            session_id,
            character=character,
            campaign_setup=campaign_setup,
        )
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    response.headers["Location"] = f"/api/v1/sessions/{session_id}"
    logger.info(
        "session.created",
        extra={
            "session_id": session_id,
            "has_character": character is not None,
            "campaign_setup_entity_count": (
                len(campaign_setup["selected_entity_ids"]) if campaign_setup is not None else 0
            ),
        },
    )
    return SessionCreateResp(session_id=session_id, capabilities={"streaming": True})


@router.get(
    "/sessions/{session_id}/messages",
    response_model=MessageListResp,
    dependencies=[Depends(require_local_token)],
)
async def list_messages(
    session_id: str,
    store: Annotated[Any, Depends(get_session_store)],
):
    session = store.get_session(session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return MessageListResp(messages=session, next_cursor=None, total=len(session))


@router.get(
    "/sessions/{session_id}/messages/{message_id}",
    response_model=MessageResp,
    dependencies=[Depends(require_local_token)],
)
async def get_message(
    session_id: str,
    message_id: str,
    store: Annotated[SessionStore, Depends(get_session_store)],
):
    if store.get_session(session_id) is None:
        logger.debug(
            "get_message: session not found",
            extra={"session_id": session_id, "message_id": message_id},
        )
        raise HTTPException(status_code=404, detail="Session not found")

    message = store.get_message(session_id, message_id)
    if message is None:
        logger.debug(
            "get_message: message not found",
            extra={"session_id": session_id, "message_id": message_id},
        )
        raise HTTPException(status_code=404, detail="Message not found")

    logger.info(
        "get_message: found",
        extra={"session_id": session_id, "message_id": message_id},
    )
    return message


@router.patch(
    "/sessions/{session_id}/messages/{message_id}",
    response_model=MessageResp,
    dependencies=[Depends(require_local_token)],
)
async def patch_message(
    session_id: str,
    message_id: str,
    payload: MessageUpdateReq,
    store: Annotated[SessionStore, Depends(get_session_store)],
):
    try:
        return correct_message(
            store=store,
            session_id=session_id,
            message_id=message_id,
            content=payload.content,
            canon=payload.canon,
        )
    except CorrectionError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc


@router.get(
    "/sessions/{session_id}/messages/{message_id}/status",
    response_model=MessageStatusResp,
    response_model_exclude_none=True,
    dependencies=[Depends(require_local_token)],
)
async def get_message_status(
    session_id: str,
    message_id: str,
    store: Annotated[SessionStore, Depends(get_session_store)],
    inference: Annotated[InferenceService, Depends(get_inference_service)],
):
    if store.get_session(session_id) is None:
        logger.debug(
            "get_message_status: session not found",
            extra={"session_id": session_id, "message_id": message_id},
        )
        raise HTTPException(status_code=404, detail="Session not found")

    msg = store.get_message(session_id, message_id)
    if msg is None:
        logger.debug(
            "get_message_status: message not found",
            extra={"session_id": session_id, "message_id": message_id},
        )
        raise HTTPException(status_code=404, detail="Message not found")

    resp: dict = {
        "message_id": message_id,
        "status": msg.get("status", "unknown"),
        "meta": msg.get("meta") or {},
    }
    try:
        queue_pos = inference.queue_position(message_id)
    except Exception as exc:  # noqa: BLE001  # Optional status data must not fail the request.
        logger.warning(
            "queue_position.unavailable",
            extra={"message_id": message_id, "error_type": type(exc).__name__},
        )
        queue_pos = None
    try:
        eta_seconds = inference.estimate_wait(message_id)
    except Exception as exc:  # noqa: BLE001  # Optional status data must not fail the request.
        logger.warning(
            "estimate_wait.unavailable",
            extra={"message_id": message_id, "error_type": type(exc).__name__},
        )
        eta_seconds = None
    if queue_pos is not None:
        resp["queue_position"] = queue_pos
    if eta_seconds is not None:
        resp["estimated_wait_seconds"] = eta_seconds

    logger.info(
        "get_message_status",
        extra={
            "session_id": session_id,
            "message_id": message_id,
            "status": resp["status"],
            "queue_position": queue_pos,
        },
    )
    return resp


@router.get(
    "/sessions/{session_id}/messages/{message_id}/stream",
    response_class=StreamingResponse,
    responses={
        200: {
            "content": {"text/event-stream": {"schema": {"type": "string"}}},
            "description": "Server-sent message events",
        }
    },
    dependencies=[Depends(require_local_token)],
)
async def stream_message(
    session_id: str,
    message_id: str,
    store: Annotated[SessionStore, Depends(get_session_store)],
    inference: Annotated[InferenceService, Depends(get_inference_service)],
):
    if store.get_session(session_id) is None:
        raise HTTPException(status_code=404, detail="Session not found")
    message = store.get_message(session_id, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")

    async def events():
        subscription = inference.subscribe(message_id, include_traces=True)
        drained = subscription.drain()
        waited = False
        try:
            while True:
                if not drained:
                    stored = store.get_message(session_id, message_id)
                    if stored is not None and stored.get("status") in {
                        "completed",
                        "error",
                        "cancelled",
                    }:
                        status = stored["status"]
                        if status == "completed":
                            from app.services.messages import find_reply

                            reply = find_reply(store, session_id, message_id)
                            yield _frame(
                                "done",
                                {
                                    "message_id": message_id,
                                    "reply_id": reply["id"] if reply is not None else None,
                                },
                            )
                        elif status == "error":
                            yield _frame(
                                "error",
                                {
                                    "message_id": message_id,
                                    "error": (stored.get("meta") or {}).get("error"),
                                },
                            )
                        else:
                            yield _frame("cancelled", {"message_id": message_id})
                        return
                    if waited:
                        return
                    drained = await subscription.wait()
                    waited = True
                    continue
                for event in drained:
                    payload = {"message_id": event.message_id}
                    if event.text is not None:
                        payload["text"] = event.text
                    if event.reply_id is not None:
                        payload["reply_id"] = event.reply_id
                    if event.error is not None:
                        payload["error"] = event.error
                    if event.trace is not None:
                        payload["trace"] = event.trace
                    yield _frame(str(event.kind), payload)
                    if str(event.kind) in {"done", "cancelled", "error"}:
                        return
                drained = await subscription.wait()
                waited = True
        finally:
            inference.unsubscribe(message_id, subscription)

    return StreamingResponse(events(), media_type="text/event-stream")


def _frame(event: str, payload: dict[str, Any]) -> str:
    return f"event: {event}\ndata: {json.dumps(payload, separators=(',', ':'))}\n\n"


@router.post(
    "/sessions/{session_id}/messages/{message_id}/cancel",
    response_model=MessageCancelResp,
    dependencies=[Depends(require_local_token)],
)
async def cancel_message(
    session_id: str,
    message_id: str,
    store: Annotated[SessionStore, Depends(get_session_store)],
    inference: Annotated[InferenceService, Depends(get_inference_service)],
):
    if store.get_session(session_id) is None:
        raise HTTPException(status_code=404, detail="Session not found")
    message = store.get_message(session_id, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")
    if message.get("status") in {"completed", "error", "cancelled"}:
        raise HTTPException(
            status_code=409,
            detail=f"Message is already {message['status']}",
        )
    if not inference.cancel(message_id):
        raise HTTPException(status_code=409, detail="Cancellation could not be recorded")
    store.update_message_status(
        session_id,
        message_id,
        "cancelled",
        {"updated_by": "cancellation_request"},
    )
    return {"message_id": message_id, "status": "cancelled", "cancelled": True}


@router.post(
    "/sessions/{session_id}/messages",
    response_model=MessageSubmitResp,
    status_code=status.HTTP_202_ACCEPTED,
    responses={
        200: {
            "model": MessageSubmitResp,
            "description": "Existing message returned for an idempotent request",
        },
        429: {
            "model": MessageQueueFullResp,
            "description": "Message was stored but the inference queue is full",
            "headers": {
                "Retry-After": {
                    "description": "Retry delay in seconds",
                    "schema": {"type": "integer"},
                }
            },
        },
    },
    dependencies=[Depends(require_local_token)],
)
async def post_message(
    session_id: str,
    payload: MessageCreateReq,
    response: Response,
    store: Annotated[Any, Depends(get_session_store)],
    inference: Annotated[Any, Depends(get_inference_service)],
):
    # Basic session existence check
    if store.get_session(session_id) is None:
        raise HTTPException(status_code=404, detail="Session not found")

    # Prompt length validation (simple heuristic)
    if len(payload.content) > MAX_INPUT_CHARS:
        raise HTTPException(
            status_code=400, detail=f"Prompt too long (max {MAX_INPUT_CHARS} characters)"
        )

    # Idempotency, message creation and enqueue are shared with the WS transport (PAT-ARCH-001).
    message, created, queued = submit_user_message(
        store=store, inference=inference, session_id=session_id, payload=payload.model_dump()
    )
    if not created:
        # Idempotent hit on client_message_id: return existing message metadata
        return JSONResponse(
            status_code=200,
            content={"message_id": message["id"], "status": message["status"]},
        )

    if not queued:
        # Queue full: inform client to retry later
        return JSONResponse(
            status_code=429,
            content={
                "status": "queued_full",
                "retry_after": MAX_QUEUE_RETRY_AFTER,
                "message_id": message["id"],
            },
            headers={"Retry-After": str(MAX_QUEUE_RETRY_AFTER)},
        )

    # Optionally compute queue position if inference exposes it (best-effort)
    queue_pos = inference.queue_position(message["id"])
    response.headers["Location"] = f"/api/v1/sessions/{session_id}/messages/{message['id']}"
    return {"message_id": message["id"], "status": "queued", "queue_position": queue_pos}


@router.post(
    "/sessions/{session_id}/messages/{message_id}/regenerate",
    response_model=MessageSubmitResp,
    status_code=status.HTTP_202_ACCEPTED,
    responses={
        429: {
            "model": MessageQueueFullResp,
            "description": "Message regeneration was requested but the inference queue is full",
            "headers": {
                "Retry-After": {
                    "description": "Retry delay in seconds",
                    "schema": {"type": "integer"},
                }
            },
        }
    },
    dependencies=[Depends(require_local_token)],
)
async def regenerate_message(
    session_id: str,
    message_id: str,
    response: Response,
    store: Annotated[Any, Depends(get_session_store)],
    inference: Annotated[Any, Depends(get_inference_service)],
):
    # message_id names the assistant reply; the source user message is re-run (ADR-0011).
    try:
        user, queued = regenerate_reply(
            store=store, inference=inference, session_id=session_id, reply_id=message_id
        )
    except CorrectionError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc

    if not queued:
        return JSONResponse(
            status_code=429,
            content={
                "status": "queued_full",
                "retry_after": MAX_QUEUE_RETRY_AFTER,
                "message_id": user["id"],
            },
            headers={"Retry-After": str(MAX_QUEUE_RETRY_AFTER)},
        )

    queue_pos = inference.queue_position(user["id"])
    response.headers["Location"] = f"/api/v1/sessions/{session_id}/messages/{user['id']}"
    return {"message_id": user["id"], "status": "queued", "queue_position": queue_pos}
