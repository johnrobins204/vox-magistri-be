# api/v1/ws.py
"""The single session WebSocket (SPEC-0004 WP-4; PAT-ARCH-001: a thin adapter).

Messages go through the shared store and helper (`app.services.messages`); the inference
worker writes the reply, and this module only reads it back from the store.
"""

from __future__ import annotations

import asyncio
import contextlib
import copy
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


async def _handle_user_message(
    ws: WebSocket, store, inference, session_id: str, data: dict[str, Any]
) -> asyncio.Task | None:
    """
    Handle a `user_message` action.

    Optional `narrative_only` (bool, default false) asks for a narrative-only reply; it is
    stored server-side as `meta.narrative_only` on the user row. Any non-bool value is
    rejected with an error before anything is stored.
    """
    # Validate before anything is stored; each failure reports an error and keeps the socket.
    if inference is None:
        await _send_error(ws, "Inference service unavailable")
        return
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        await _send_error(ws, "text is required")
        return
    if len(text) > MAX_INPUT_CHARS:
        await _send_error(ws, f"text too long (max {MAX_INPUT_CHARS} characters)")
        return
    client_message_id = data.get("client_message_id")
    if client_message_id is not None and not isinstance(client_message_id, str):
        await _send_error(ws, "client_message_id must be a string")
        return
    narrative_only = data.get("narrative_only", False)
    if not isinstance(narrative_only, bool):
        await _send_error(ws, "narrative_only must be a boolean")
        return

    message, created, queued = submit_user_message(
        store=store,
        inference=inference,
        session_id=session_id,
        payload={
            "client_message_id": client_message_id,
            "role": "user",
            "content": text,
            "meta": None,
            "narrative_only": narrative_only,
        },
    )
    await ws_send(ws, {"type": "entry", "entry": message})

    if created and not queued:
        await _send_error(ws, "Inference queue full; try again later", message_id=message["id"])
        return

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


async def _await_reply(
    ws: WebSocket, store, inference, session_id: str, user_message: dict[str, Any]
) -> None:
    """Forward service events for `user_message`; persist/reply ordering is worker-owned."""
    user_id = user_message["id"]
    subscribe = getattr(inference, "subscribe", None)
    if callable(subscribe):
        try:
            subscription = subscribe(user_id, include_traces=True)
        except TypeError:
            subscription = subscribe(user_id)
    else:
        subscription = None
    traces: list[dict[str, Any]] = []

    async def send_stored_terminal() -> bool:
        stored = store.get_message(session_id, user_id)
        if stored is None or stored.get("status") not in TERMINAL_STATUSES:
            return False
        status = stored["status"]
        if status == "completed":
            reply = find_reply(store, session_id, user_id)
            if reply is None:
                await _send_error(
                    ws,
                    "Completed message has no durable reply",
                    message_id=user_id,
                )
                return True
            await ws_send(ws, {"type": "entry", "entry": reply})
            await ws_send(
                ws,
                {
                    "type": "done",
                    "message_id": user_id,
                    "reply_id": reply["id"],
                },
            )
            return True
        if status == "error":
            await _send_error(
                ws,
                (stored.get("meta") or {}).get("error") or "Inference failed",
                message_id=user_id,
            )
            return True
        await ws_send(ws, {"type": "cancelled", "message_id": user_id})
        return True

    try:
        try:
            async with asyncio.timeout(_reply_timeout_seconds(inference)):
                while True:
                    if subscription is not None:
                        events = await subscription.wait()
                    else:
                        await asyncio.Future()
                        events = []

                    for event in events:
                        kind = str(event.kind)
                        if kind == "trace":
                            if event.trace is not None:
                                traces.append(event.trace)
                        elif kind == "token":
                            await ws_send(
                                ws,
                                {
                                    "type": "token",
                                    "message_id": user_id,
                                    "content": event.text or "",
                                },
                            )
                        elif kind == "done":
                            reply = find_reply(store, session_id, user_id)
                            if reply is None:
                                await _send_error(
                                    ws,
                                    "Completed message has no durable reply",
                                    message_id=user_id,
                                )
                                return
                            reply_event: dict[str, Any] = {
                                "type": "entry",
                                "entry": reply,
                            }
                            if traces:
                                reply_event["traces"] = copy.deepcopy(traces)
                            await ws_send(ws, reply_event)
                            await ws_send(
                                ws,
                                {
                                    "type": "done",
                                    "message_id": user_id,
                                    "reply_id": reply["id"],
                                },
                            )
                            return
                        elif kind == "cancelled":
                            await ws_send(ws, {"type": "cancelled", "message_id": user_id})
                            return
                        elif kind == "error":
                            await _send_error(
                                ws,
                                event.error or "Inference failed",
                                message_id=user_id,
                            )
                            return

                    if not events:
                        if await send_stored_terminal():
                            return
                        await asyncio.Future()
        except TimeoutError:
            if await send_stored_terminal():
                return
            await _send_error(ws, "Timed out waiting for reply", message_id=user_id)
    finally:
        if subscription is not None:
            unsubscribe = getattr(inference, "unsubscribe", None)
            if callable(unsubscribe):
                unsubscribe(user_id, subscription)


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

    try:
        await ws.accept()
        await ws_send(ws, {"type": "snapshot", **build_snapshot(session_store, session_id)})
        reply_tasks: set[asyncio.Task] = set()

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

            action = data.get("action")
            if action == "user_message":
                task = await _handle_user_message(ws, session_store, inference, session_id, data)
                if task is not None:
                    _track_reply_task(reply_tasks, task)
            elif action == "regenerate":
                task = await _handle_regenerate(ws, session_store, inference, session_id, data)
                if task is not None:
                    _track_reply_task(reply_tasks, task)
            elif action == "cancel":
                message_id = data.get("message_id")
                if not isinstance(message_id, str) or not message_id:
                    await _send_error(ws, "message_id is required")
                else:
                    message = session_store.get_message(session_id, message_id)
                    if message is None:
                        await _send_error(ws, "Message not found", message_id=message_id)
                    elif message.get("status") in TERMINAL_STATUSES:
                        await _send_error(
                            ws,
                            f"Message is already {message['status']}",
                            message_id=message_id,
                        )
                    elif inference is None or not inference.cancel(message_id):
                        await _send_error(
                            ws,
                            "Cancellation could not be recorded",
                            message_id=message_id,
                        )
                    else:
                        session_store.update_message_status(
                            session_id,
                            message_id,
                            "cancelled",
                            {"updated_by": "cancellation_request"},
                        )
            elif action == "status":
                queue_position = None
                estimated_wait = None
                if inference is not None:
                    queue_position = inference.queue_position(None)
                    estimated_wait = inference.estimate_wait(None)
                await ws_send(
                    ws,
                    {
                        "type": "status",
                        "queue_position": queue_position,
                        "estimated_wait_seconds": estimated_wait,
                    },
                )
            else:
                await _send_error(ws, f"Unknown action: {action}")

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
