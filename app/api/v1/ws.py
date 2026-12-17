# api/v1/ws.py
"""The single session WebSocket (SPEC-0004 WP-4; PAT-ARCH-001: a thin adapter).

Messages go through the shared store and helper (`app.services.messages`); the inference
worker writes the reply, and this module only reads it back from the store.
"""

from __future__ import annotations

import asyncio
import contextlib
import copy
from dataclasses import dataclass, field
from typing import Any

from fastapi import APIRouter, Depends, Query, WebSocket, WebSocketDisconnect
from fastapi.encoders import jsonable_encoder

from app.config import get_settings
from app.deps import get_inference_service, get_session_store, is_valid_local_token
from app.schemas.v1 import MessageResp, SessionSnapshotResp
from app.services.logger import get_logger
from app.services.messages import (
    MAX_INPUT_CHARS,
    CorrectionError,
    build_snapshot,
    find_reply,
    regenerate_reply,
    submit_user_message,
)

logger = get_logger(__name__)

router = APIRouter(prefix="/api/v1/ws", tags=["websocket"])

TERMINAL_STATUSES = {"completed", "error", "cancelled"}
WS_REPLY_MARGIN_SECONDS = 10.0


def _reply_timeout_seconds(inference) -> float:
    per_job = float(get_settings().ollama.timeout_seconds) + WS_REPLY_MARGIN_SECONDS
    waiting = inference.queue_position(None) or 0
    # waiting jobs (including ours) plus one that may already be running
    return per_job * (waiting + 1)


async def ws_send(ws: WebSocket, payload: dict[str, Any]) -> None:
    projected = copy.deepcopy(payload)
    event_type = projected.get("type")
    if event_type == "snapshot":
        snapshot = SessionSnapshotResp.model_validate(
            {key: value for key, value in projected.items() if key != "type"}
        )
        projected = {
            "type": "snapshot",
            **snapshot.model_dump(mode="json", exclude_unset=True),
        }
    elif event_type == "entry":
        projected["entry"] = MessageResp.model_validate(projected["entry"]).model_dump(
            mode="json", exclude_unset=True
        )

    # Stored messages hold datetimes; jsonable_encoder makes other values JSON-safe.
    # Errors are not swallowed: a disconnect reaches the handler's outer except, anything
    # else is a bug and propagates.
    await ws.send_json(jsonable_encoder(projected))


async def _send_error(ws: WebSocket, message: str, message_id: str | None = None) -> None:
    event: dict[str, Any] = {"type": "error", "message": message}
    if message_id is not None:
        event["message_id"] = message_id
    await ws_send(ws, event)


@dataclass
class _ReplyStreamState:
    ws: WebSocket
    store: Any
    session_id: str
    user_id: str
    traces: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class _WsActionContext:
    ws: WebSocket
    session_store: Any
    inference: Any
    session_id: str
    reply_tasks: set[asyncio.Task]


def _validate_user_message_data(data: dict[str, Any]) -> tuple[str | None, dict[str, Any] | None]:
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        return "text is required", None
    if len(text) > MAX_INPUT_CHARS:
        return f"text too long (max {MAX_INPUT_CHARS} characters)", None
    client_message_id = data.get("client_message_id")
    if client_message_id is not None and not isinstance(client_message_id, str):
        return "client_message_id must be a string", None
    narrative_only = data.get("narrative_only", False)
    if not isinstance(narrative_only, bool):
        return "narrative_only must be a boolean", None
    return None, {
        "client_message_id": client_message_id,
        "role": "user",
        "content": text,
        "meta": None,
        "narrative_only": narrative_only,
    }


async def _handle_user_message(
    ws: WebSocket, store, inference, session_id: str, data: dict[str, Any]
) -> asyncio.Task | None:
    """
    Handle a `user_message` action.

    Optional `narrative_only` (bool, default false) asks for a narrative-only reply; it is
    stored server-side as `meta.narrative_only` on the user row. Any non-bool value is
    rejected with an error before anything is stored.
    """
    if inference is None:
        await _send_error(ws, "Inference service unavailable")
        return None
    err, payload = _validate_user_message_data(data)
    if err is not None or payload is None:
        await _send_error(ws, err or "Invalid request")
        return None

    message, created, queued = submit_user_message(
        store=store,
        inference=inference,
        session_id=session_id,
        payload=payload,
    )
    await ws_send(ws, {"type": "entry", "entry": message})

    if created and not queued:
        await _send_error(ws, "Inference queue full; try again later", message_id=message["id"])
        return None

    return asyncio.create_task(_await_reply(ws, store, inference, session_id, message))


async def _handle_regenerate(
    ws: WebSocket, store, inference, session_id: str, data: dict[str, Any]
) -> asyncio.Task | None:
    # Same validation-first shape as user_message; the worker revises the reply in place.
    if inference is None:
        await _send_error(ws, "Inference service unavailable")
        return
    message_id = data.get("message_id")
    if not isinstance(message_id, str) or not message_id:
        await _send_error(ws, "message_id is required")
        return

    try:
        user, queued = regenerate_reply(
            store=store, inference=inference, session_id=session_id, reply_id=message_id
        )
    except CorrectionError as exc:
        await _send_error(ws, exc.detail)
        return

    if not queued:
        await _send_error(ws, "Inference queue full; try again later", message_id=user["id"])
        return

    await ws_send(ws, {"type": "entry", "entry": user})
    return asyncio.create_task(_await_reply(ws, store, inference, session_id, user))


def _track_reply_task(reply_tasks: set[asyncio.Task], task: asyncio.Task) -> None:
    def completed(done: asyncio.Task) -> None:
        reply_tasks.discard(done)
        if done.cancelled():
            return
        error = done.exception()
        if error is not None:
            logger.error(
                "ws.reply_task.failed",
                extra={"error_type": type(error).__name__},
                exc_info=(type(error), error, error.__traceback__),
            )

    task.add_done_callback(completed)
    reply_tasks.add(task)


def _subscribe_events(inference: Any, user_id: str) -> Any:
    subscribe = getattr(inference, "subscribe", None)
    if not callable(subscribe):
        return None
    try:
        return subscribe(user_id, include_traces=True)
    except TypeError:
        return subscribe(user_id)


async def _send_stored_terminal(
    ws: WebSocket, store: Any, session_id: str, user_id: str
) -> bool:
    stored = store.get_message(session_id, user_id)
    if stored is None or stored.get("status") not in TERMINAL_STATUSES:
        return False
    status = stored["status"]
    if status == "completed":
        reply = find_reply(store, session_id, user_id)
        if reply is None:
            await _send_error(ws, "Completed message has no durable reply", message_id=user_id)
            return True
        await ws_send(ws, {"type": "entry", "entry": reply})
        await ws_send(ws, {"type": "done", "message_id": user_id, "reply_id": reply["id"]})
        return True
    if status == "error":
        error = (stored.get("meta") or {}).get("error") or "Inference failed"
        await _send_error(ws, error, message_id=user_id)
        return True
    await ws_send(ws, {"type": "cancelled", "message_id": user_id})
    return True


async def _dispatch_reply_event(state: _ReplyStreamState, event: Any) -> bool:
    kind = str(event.kind)
    if kind == "trace":
        if event.trace is not None:
            state.traces.append(event.trace)
        return False
    if kind == "token":
        await ws_send(
            state.ws,
            {"type": "token", "message_id": state.user_id, "content": event.text or ""},
        )
        return False
    if kind == "done":
        reply = find_reply(state.store, state.session_id, state.user_id)
        if reply is None:
            await _send_error(
                state.ws, "Completed message has no durable reply", message_id=state.user_id
            )
            return True
        reply_event: dict[str, Any] = {"type": "entry", "entry": reply}
        if state.traces:
            reply_event["traces"] = copy.deepcopy(state.traces)
        await ws_send(state.ws, reply_event)
        await ws_send(
            state.ws, {"type": "done", "message_id": state.user_id, "reply_id": reply["id"]}
        )
        return True
    if kind in {"cancelled", "error"}:
        msg = (
            {"type": "cancelled", "message_id": state.user_id}
            if kind == "cancelled"
            else {
                "type": "error",
                "message": event.error or "Inference failed",
                "message_id": state.user_id,
            }
        )
        await ws_send(state.ws, msg)
        return True
    return False


async def _drain_reply_events(state: _ReplyStreamState, subscription: Any) -> None:
    while True:
        if subscription is not None:
            events = await subscription.wait()
        else:
            await asyncio.Future()
            events = []

        for event in events:
            if await _dispatch_reply_event(state, event):
                return

        if not events:
            if await _send_stored_terminal(state.ws, state.store, state.session_id, state.user_id):
                return
            await asyncio.Future()


async def _await_reply(
    ws: WebSocket, store, inference, session_id: str, user_message: dict[str, Any]
) -> None:
    """Forward service events for `user_message`; persist/reply ordering is worker-owned."""
    user_id = user_message["id"]
    subscription = _subscribe_events(inference, user_id)
    state = _ReplyStreamState(ws=ws, store=store, session_id=session_id, user_id=user_id)

    try:
        try:
            async with asyncio.timeout(_reply_timeout_seconds(inference)):
                await _drain_reply_events(state, subscription)
        except TimeoutError:
            if not await _send_stored_terminal(ws, store, session_id, user_id):
                await _send_error(ws, "Timed out waiting for reply", message_id=user_id)
    finally:
        if subscription is not None:
            unsubscribe = getattr(inference, "unsubscribe", None)
            if callable(unsubscribe):
                unsubscribe(user_id, subscription)


async def _handle_cancel(
    ws: WebSocket, session_store: Any, inference: Any, session_id: str, data: dict[str, Any]
) -> None:
    message_id = data.get("message_id")
    if not isinstance(message_id, str) or not message_id:
        await _send_error(ws, "message_id is required")
        return
    message = session_store.get_message(session_id, message_id)
    if message is None:
        await _send_error(ws, "Message not found", message_id=message_id)
        return
    if message.get("status") in TERMINAL_STATUSES:
        await _send_error(ws, f"Message is already {message['status']}", message_id=message_id)
        return
    if inference is None or not inference.cancel(message_id):
        await _send_error(ws, "Cancellation could not be recorded", message_id=message_id)
        return
    session_store.update_message_status(
        session_id,
        message_id,
        "cancelled",
        {"updated_by": "cancellation_request"},
    )


async def _handle_status(ws: WebSocket, inference: Any) -> None:
    queue_position = inference.queue_position(None) if inference is not None else None
    estimated_wait = inference.estimate_wait(None) if inference is not None else None
    await ws_send(
        ws,
        {
            "type": "status",
            "queue_position": queue_position,
            "estimated_wait_seconds": estimated_wait,
        },
    )


async def _dispatch_ws_action(ctx: _WsActionContext, data: dict[str, Any]) -> None:
    action = data.get("action")
    if action in {"user_message", "regenerate"}:
        handler = _handle_user_message if action == "user_message" else _handle_regenerate
        task = await handler(ctx.ws, ctx.session_store, ctx.inference, ctx.session_id, data)
        if task is not None:
            _track_reply_task(ctx.reply_tasks, task)
    elif action == "cancel":
        await _handle_cancel(ctx.ws, ctx.session_store, ctx.inference, ctx.session_id, data)
    elif action == "status":
        await _handle_status(ctx.ws, ctx.inference)
    else:
        await _send_error(ctx.ws, f"Unknown action: {action}")


@router.websocket("/sessions/{session_id}")
async def ws_session(
    ws: WebSocket,
    session_id: str,
    token: str | None = Query(None),
    session_store=Depends(get_session_store),
    inference=Depends(get_inference_service),
):
    if not is_valid_local_token(token):
        await ws.close(code=1008)
        return

    # Unknown sessions are rejected before accept(); nothing is auto-created.
    if session_store.get_session(session_id) is None:
        await ws.close(code=1008)
        return

    reply_tasks: set[asyncio.Task] = set()
    try:
        await ws.accept()
        await ws_send(ws, {"type": "snapshot", **build_snapshot(session_store, session_id)})

        while True:
            try:
                data = await ws.receive_json()
            except ValueError:
                # Malformed frame (JSONDecodeError is a ValueError): report it, keep the socket.
                await _send_error(ws, "Expected a JSON object")
                continue
            if not isinstance(data, dict):
                await _send_error(ws, "Expected a JSON object")
                continue
            await _dispatch_ws_action(
                _WsActionContext(
                    ws=ws,
                    session_store=session_store,
                    inference=inference,
                    session_id=session_id,
                    reply_tasks=reply_tasks,
                ),
                data,
            )

    except WebSocketDisconnect:
        # Client went away; nothing to report.
        for task in tuple(reply_tasks):
            task.cancel()
        return
    except Exception:
        logger.exception("ws.session.failed", extra={"session_id": session_id})
        with contextlib.suppress(RuntimeError, WebSocketDisconnect):
            await ws.close(code=1011)
        return
