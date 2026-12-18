"""Queue-backed sync iterator adapting a private-loop async stream."""

from __future__ import annotations

import asyncio
import threading
from collections.abc import Awaitable, Callable, Iterator
from concurrent.futures import CancelledError as FutureCancelledError
from concurrent.futures import Future
from queue import Queue

from app.intelligence.client.contracts import IntelligenceError
from app.services.logger import get_logger

logger = get_logger(__name__)

_TOKEN = "token"
_END = "end"
_ERROR = "error"
_STOP = "stop"

_DEFAULT_START_WAIT_SECONDS = 0.05
_DEFAULT_CLOSE_WAIT_SECONDS = 5.0

StreamQueue = Queue[tuple[str, object | None]]
StreamFactory = Callable[[StreamQueue, threading.Event, threading.Event], Awaitable[None]]


class _SyncStreamIterator(Iterator[str]):
    """Adapt one private-loop async stream to the closeable sync facade."""

    def __init__(
        self,
        submit: Callable[[Callable[[], Awaitable[None]]], Future[None]],
        stream_factory: StreamFactory,
        *,
        start_wait_seconds: float = _DEFAULT_START_WAIT_SECONDS,
        close_wait_seconds: float = _DEFAULT_CLOSE_WAIT_SECONDS,
    ):
        self._queue: StreamQueue = Queue()
        self._closed = False
        self._ended = False
        self._state_lock = threading.Lock()
        self._started = threading.Event()
        self._complete = threading.Event()
        self._start_wait_seconds = start_wait_seconds
        self._close_wait_seconds = close_wait_seconds
        self._future: Future[None] = submit(
            lambda: stream_factory(self._queue, self._started, self._complete)
        )

    def __iter__(self) -> _SyncStreamIterator:
        return self

    def __enter__(self) -> _SyncStreamIterator:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def __next__(self) -> str:
        with self._state_lock:
            if self._ended:
                raise StopIteration
        kind, value = self._queue.get()
        if kind == _TOKEN:
            return str(value)
        if kind == _ERROR:
            error = value
            if not isinstance(error, BaseException):
                error = IntelligenceError("Intelligence request failed: unknown stream error")
            with self._state_lock:
                self._ended = True
            raise error
        with self._state_lock:
            self._ended = True
        raise StopIteration

    def close(self) -> None:
        with self._state_lock:
            if self._closed:
                return
            self._closed = True
            self._ended = True
        self._queue.put((_STOP, None))
        if not self._future.done():
            self._future.cancel()
        if self._started.wait(timeout=self._start_wait_seconds):
            self._complete.wait(timeout=self._close_wait_seconds)
        try:
            self._future.result(timeout=self._close_wait_seconds)
        except TimeoutError:
            logger.warning(
                "ollama.stream_close_timeout",
                extra={"timeout_seconds": self._close_wait_seconds},
            )
        except (asyncio.CancelledError, FutureCancelledError, RuntimeError):
            pass
