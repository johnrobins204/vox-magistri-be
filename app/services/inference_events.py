"""Event, subscription, and job primitives for OllamaInferenceService."""

from __future__ import annotations

import asyncio
import threading
import time
from dataclasses import dataclass, field
from queue import Empty, Queue
from typing import Any

from app.intelligence.tools import ToolError
from app.intelligence.workflows import WorkflowCancelled
from app.intelligence.workflows.contracts import PUBLIC_WORKFLOW_ERROR
from app.services.tool_service import UnknownToolError
from app.type_defs import InferenceEventKind

MAX_QUEUE_SIZE = 3
MAX_TERMINAL_EVENTS = 100


def _public_error_message(exc: Exception) -> str:
    if isinstance(exc, ToolError | UnknownToolError):
        return str(exc)
    return PUBLIC_WORKFLOW_ERROR


@dataclass(frozen=True)
class InferenceEvent:
    kind: InferenceEventKind
    message_id: str
    text: str | None = None
    reply_id: str | None = None
    error: str | None = None
    trace: dict[str, Any] | None = None

    @property
    def type(self) -> str:
        return str(self.kind)

    def __getitem__(self, key: str) -> Any:
        return getattr(self, key)


class InferenceSubscription:
    def __init__(self, *, include_traces: bool = False):
        self.include_traces = include_traces
        self._queue: Queue[InferenceEvent] = Queue()
        self._wakeup_lock = threading.Lock()
        self._waiter: tuple[asyncio.AbstractEventLoop, asyncio.Future[None]] | None = None
        self._closed = False

    def put(self, event: InferenceEvent) -> None:
        with self._wakeup_lock:
            if self._closed:
                return
            self._queue.put_nowait(event)
            waiter = self._waiter
            self._waiter = None
        if waiter is not None:
            loop, future = waiter
            loop.call_soon_threadsafe(self._wake, future)

    @staticmethod
    def _wake(future: asyncio.Future[None]) -> None:
        if not future.done():
            future.set_result(None)

    def drain(self) -> list[InferenceEvent]:
        events: list[InferenceEvent] = []
        while True:
            try:
                events.append(self._queue.get_nowait())
            except Empty:
                return events

    async def wait(self) -> list[InferenceEvent]:
        loop = asyncio.get_running_loop()
        with self._wakeup_lock:
            if not self._queue.empty():
                return self.drain()
            if self._closed:
                return []
            future: asyncio.Future[None] = loop.create_future()
            self._waiter = (loop, future)
        try:
            await future
        finally:
            with self._wakeup_lock:
                if self._waiter is not None and self._waiter[1] is future:
                    self._waiter = None
        return self.drain()

    def close(self) -> None:
        with self._wakeup_lock:
            if self._closed:
                return
            self._closed = True
            waiter = self._waiter
            self._waiter = None
        if waiter is not None:
            loop, future = waiter
            loop.call_soon_threadsafe(self._wake, future)


class InferenceCancelled(WorkflowCancelled, RuntimeError):
    pass


@dataclass
class InferenceJob:
    session_id: str
    message_id: str
    prompt: str
    store: Any
    enqueued_at: float = field(default_factory=time.time)
    ready: threading.Event = field(default_factory=threading.Event)
    accepted: bool = False
