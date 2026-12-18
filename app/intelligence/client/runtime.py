"""Private-loop async HTTP runtime owning one pooled httpx.AsyncClient."""

from __future__ import annotations

import asyncio
import threading
from collections.abc import Awaitable, Callable
from concurrent.futures import Future
from contextlib import AbstractAsyncContextManager, suppress
from typing import Any, TypeVar

import httpx

from app.services.logger import get_logger

logger = get_logger(__name__)

_THREAD_NAME = "ollama-http-client"
_DEFAULT_CONNECT_TIMEOUT_SECONDS = 5.0
_DEFAULT_SHUTDOWN_TIMEOUT_SECONDS = 5.0

T = TypeVar("T")


class _RuntimeClosedError(RuntimeError):
    """Raised when work is submitted after the runtime has been closed."""


class _AsyncHttpRuntime:
    """Own one daemon thread, event loop, and long-lived pooled httpx.AsyncClient."""

    def __init__(
        self,
        timeout_seconds: float,
        *,
        connect_timeout_seconds: float = _DEFAULT_CONNECT_TIMEOUT_SECONDS,
        shutdown_timeout_seconds: float = _DEFAULT_SHUTDOWN_TIMEOUT_SECONDS,
    ):
        if timeout_seconds <= 0 or connect_timeout_seconds <= 0 or shutdown_timeout_seconds <= 0:
            raise ValueError("Runtime timeouts must be positive.")
        self._connect_timeout = min(timeout_seconds, connect_timeout_seconds)
        self._shutdown_timeout = shutdown_timeout_seconds
        self._http_timeout = httpx.Timeout(timeout_seconds, connect=self._connect_timeout)
        self._state_lock = threading.Lock()
        self._closed = False
        self._loop = asyncio.new_event_loop()
        self._ready = threading.Event()
        self._startup_error: BaseException | None = None
        self._thread = threading.Thread(
            target=self._loop_main,
            name=_THREAD_NAME,
            daemon=True,
        )
        self._thread.start()
        self._ready.wait()
        if self._startup_error is not None:
            self._thread.join()
            raise self._startup_error

    def _request_timeout(self, timeout: float) -> httpx.Timeout:
        return httpx.Timeout(timeout, connect=min(timeout, self._connect_timeout))

    def _loop_main(self) -> None:
        asyncio.set_event_loop(self._loop)
        try:
            self._http = httpx.AsyncClient(timeout=self._http_timeout)
        except (ImportError, RuntimeError, TypeError, ValueError) as exc:
            self._startup_error = exc
            self._ready.set()
            return
        self._ready.set()
        try:
            self._loop.run_forever()
        finally:
            self._loop.close()

    def submit(self, operation: Callable[[], Awaitable[T]]) -> Future[T]:
        with self._state_lock:
            if self._closed:
                raise _RuntimeClosedError("Ollama client is closed.")
            future = asyncio.run_coroutine_threadsafe(operation(), self._loop)
        return future

    def run(self, operation: Callable[[], Awaitable[T]]) -> T:
        return self.submit(operation).result()

    async def get(self, url: str, *, timeout: float) -> httpx.Response:
        return await self._http.get(url, timeout=self._request_timeout(timeout))

    async def post(
        self, url: str, *, json: dict[str, Any], timeout: float
    ) -> httpx.Response:
        return await self._http.post(url, json=json, timeout=self._request_timeout(timeout))

    def stream(
        self, method: str, url: str, *, json: dict[str, Any], timeout: float
    ) -> AbstractAsyncContextManager[httpx.Response]:
        return self._http.stream(method, url, json=json, timeout=self._request_timeout(timeout))

    async def _close_async(self) -> None:
        current = asyncio.current_task()
        pending = [task for task in asyncio.all_tasks() if task is not current]
        for task in pending:
            task.cancel()
        if pending:
            await asyncio.gather(*pending, return_exceptions=True)
        await self._http.aclose()

    def close(self) -> None:
        """Close the pool and stop the private I/O loop. Safe to call repeatedly."""
        with self._state_lock:
            if self._closed:
                return
            self._closed = True
        future: Future[None] | None = None
        try:
            future = asyncio.run_coroutine_threadsafe(self._close_async(), self._loop)
            future.result(timeout=self._shutdown_timeout)
        except TimeoutError:
            if future is not None:
                future.cancel()
            logger.warning(
                "ollama.runtime_close_timeout",
                extra={"timeout_seconds": self._shutdown_timeout},
            )
        except RuntimeError:
            pass
        finally:
            with suppress(RuntimeError):
                self._loop.call_soon_threadsafe(self._loop.stop)
            self._thread.join(timeout=self._shutdown_timeout)
            if self._thread.is_alive():
                logger.warning(
                    "ollama.runtime_thread_still_alive",
                    extra={"timeout_seconds": self._shutdown_timeout},
                )
