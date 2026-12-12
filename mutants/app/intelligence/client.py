"""
Intelligence client protocol and a small Ollama-backed implementation.

Design goals:
- Keep a simple sync interface for the inference service.
- Raise IntelligenceError for transport or response issues.
- Own one pooled async HTTP client and isolate its event loop from callers.
"""

from __future__ import annotations

import asyncio
import json
import math
import threading
from collections.abc import Awaitable, Callable, Iterator
from concurrent.futures import CancelledError as FutureCancelledError
from concurrent.futures import Future
from queue import Queue
from typing import Protocol, TypeVar

import httpx

from app.services.logger import get_logger

logger = get_logger(__name__)

T = TypeVar("T")
_TOKEN = "token"
_END = "end"
_ERROR = "error"
_STOP = "stop"


class IntelligenceError(RuntimeError):
    """Raised for any intelligence client errors."""


class IntelligenceClient(Protocol):
    def chat(self, messages: list[dict[str, str]], *, model: str | None = None) -> str: ...

    def generate(self, prompt: str, *, model: str | None = None) -> str: ...

    def embed(self, text: str, *, model: str | None = None) -> list[float]: ...

    def chat_stream(
        self, messages: list[dict[str, str]], *, model: str | None = None
    ) -> Iterator[str]: ...

    def probe_health(self, *, model: str | None = None) -> bool: ...

    def close(self) -> None: ...


class _SyncStreamIterator(Iterator[str]):
    """Adapt one private-loop async stream to the existing closeable sync facade."""

    def __init__(
        self,
        owner: OllamaClient,
        messages: list[dict[str, str]],
        model_name: str,
    ):
        self._queue: Queue[tuple[str, object | None]] = Queue()
        self._closed = False
        self._ended = False
        self._error: BaseException | None = None
        self._state_lock = threading.Lock()
        self._started = threading.Event()
        self._complete = threading.Event()
        self._future: Future[None] = owner._submit(
            lambda: owner._stream_chat(
                messages,
                model_name,
                self._queue,
                self._started,
                self._complete,
            )
        )

    def __iter__(self) -> _SyncStreamIterator:
        return self

    def __next__(self) -> str:
        with self._state_lock:
            if self._ended:
                if self._error is not None:
                    raise StopIteration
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
                self._error = error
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
        if self._started.wait(timeout=0.05):
            self._complete.wait(timeout=5.0)
        try:
            self._future.result()
        except (asyncio.CancelledError, FutureCancelledError, RuntimeError):
            pass


class OllamaClient:
    """Ollama wrapper with one long-lived pooled AsyncClient."""

    def __init__(self, base_url: str, default_model: str, timeout_seconds: float = 30.0):
        self._base_url = base_url.rstrip("/")
        self._default_model = default_model
        self._timeout = timeout_seconds
        self._state_lock = threading.Lock()
        self._closed = False
        self._loop = asyncio.new_event_loop()
        self._ready = threading.Event()
        self._startup_error: BaseException | None = None
        self._thread = threading.Thread(
            target=self._loop_main,
            name="ollama-http-client",
            daemon=True,
        )
        self._thread.start()
        self._ready.wait()
        if self._startup_error is not None:
            self._thread.join()
            raise self._startup_error

    def _loop_main(self) -> None:
        asyncio.set_event_loop(self._loop)
        try:
            self._http = httpx.AsyncClient(timeout=self._timeout)
        except (ImportError, RuntimeError, TypeError, ValueError) as exc:
            self._startup_error = exc
            self._ready.set()
            return
        self._ready.set()
        try:
            self._loop.run_forever()
        finally:
            self._loop.close()

    def _submit(self, operation: Callable[[], Awaitable[T]]) -> Future[T]:
        with self._state_lock:
            if self._closed:
                raise RuntimeError("Ollama client is closed.")
            future = asyncio.run_coroutine_threadsafe(operation(), self._loop)
        return future

    def _run(self, operation: Callable[[], Awaitable[T]]) -> T:
        return self._submit(operation).result()

    async def _available_models_async(self) -> str:
        try:
            response = await self._http.get(f"{self._base_url}/api/tags", timeout=5)
            response.raise_for_status()
            tags = response.json().get("models", [])
            return ", ".join(tag.get("model", tag.get("name", "?")) for tag in tags) or "none"
        except Exception:
            return "unknown"

    def _available_models(self) -> str:
        try:
            return self._run(self._available_models_async)
        except (FutureCancelledError, RuntimeError):
            return "unknown"

    async def _chat(
        self,
        messages: list[dict[str, str]],
        model_name: str,
    ) -> httpx.Response:
        return await self._http.post(
            f"{self._base_url}/api/chat",
            json={
                "model": model_name,
                "messages": messages,
                "stream": False,
            },
            timeout=self._timeout,
        )

    def chat(self, messages: list[dict[str, str]], *, model: str | None = None) -> str:
        model_name = model or self._default_model
        try:
            response = self._run(lambda: self._chat(messages, model_name))
            response.raise_for_status()
            content = response.json().get("message", {}).get("content")
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == 404:
                detail = f"model '{model_name}' not found. Available: {self._available_models()}"
            else:
                detail = exc.response.text or str(exc)
            logger.error("Ollama HTTP error: %s", detail)
            raise IntelligenceError(f"Intelligence request failed: {detail}") from exc
        except Exception as exc:
            logger.exception("Ollama request failed")
            raise IntelligenceError(f"Intelligence request failed: {exc}") from exc

        if not content:
            raise IntelligenceError("Intelligence endpoint returned an empty response.")
        return str(content)

    def generate(self, prompt: str, *, model: str | None = None) -> str:
        return self.chat([{"role": "user", "content": prompt}], model=model)

    async def _embed(self, text: str, model_name: str) -> object:
        response = await self._http.post(
            f"{self._base_url}/api/embed",
            json={"model": model_name, "input": text},
            timeout=self._timeout,
        )
        response.raise_for_status()
        return response.json()

    def embed(self, text: str, *, model: str | None = None) -> list[float]:
        model_name = model or self._default_model
        try:
            payload = self._run(lambda: self._embed(text, model_name))
        except httpx.HTTPStatusError as exc:
            logger.error("Ollama embed HTTP error", extra={"status": exc.response.status_code})
            raise IntelligenceError("Embedding request failed.") from exc
        except Exception as exc:
            logger.warning("Ollama embed request failed", extra={"error_type": type(exc).__name__})
            raise IntelligenceError("Embedding request failed.") from exc

        if not isinstance(payload, dict):
            raise IntelligenceError("Embedding endpoint returned an invalid response.")
        embeddings = payload.get("embeddings")
        if isinstance(embeddings, list) and embeddings:
            vector = embeddings[0]
        else:
            vector = payload.get("embedding")
        if not isinstance(vector, list) or not vector:
            raise IntelligenceError("Embedding endpoint returned an empty vector.")
        if not all(
            isinstance(value, int | float) and not isinstance(value, bool) for value in vector
        ):
            raise IntelligenceError("Embedding endpoint returned an invalid vector.")
        result = [float(value) for value in vector]
        if not all(math.isfinite(value) for value in result):
            raise IntelligenceError("Embedding endpoint returned a non-finite vector.")
        return result

    async def _stream_chat(
        self,
        messages: list[dict[str, str]],
        model_name: str,
        output: Queue[tuple[str, object | None]],
        started: threading.Event,
        complete: threading.Event,
    ) -> None:
        started.set()
        try:
            async with self._http.stream(
                "POST",
                f"{self._base_url}/api/chat",
                json={
                    "model": model_name,
                    "messages": messages,
                    "stream": True,
                },
                timeout=self._timeout,
            ) as response:
                response.raise_for_status()
                pending = ""
                async for line in response.aiter_lines():
                    if line is None:
                        continue
                    text = str(line)
                    if not text:
                        continue
                    pending += text
                    if pending.endswith("\n"):
                        pending = pending[:-1]

                    while pending:
                        try:
                            payload, end = json.JSONDecoder().raw_decode(pending)
                        except json.JSONDecodeError:
                            break

                        pending = pending[end:].lstrip()
                        if not isinstance(payload, dict):
                            raise IntelligenceError(
                                "Intelligence endpoint returned an invalid streaming response."
                            )
                        if payload.get("done") is True:
                            return

                        message = payload.get("message")
                        if not isinstance(message, dict):
                            raise IntelligenceError(
                                "Intelligence endpoint returned an invalid streaming response."
                            )
                        content = message.get("content")
                        if not isinstance(content, str):
                            raise IntelligenceError(
                                "Intelligence endpoint returned an invalid streaming response."
                            )
                        if content:
                            output.put((_TOKEN, content))
                if pending:
                    raise IntelligenceError("Intelligence endpoint returned malformed NDJSON.")
        except IntelligenceError as exc:
            output.put((_ERROR, exc))
        except httpx.HTTPStatusError as exc:
            try:
                detail = exc.response.text
            except httpx.ResponseNotRead:
                await exc.response.aread()
                detail = exc.response.text
            detail = detail or str(exc)
            output.put((_ERROR, IntelligenceError(f"Intelligence request failed: {detail}")))
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            logger.exception("Ollama streaming request failed")
            output.put((_ERROR, IntelligenceError(f"Intelligence request failed: {exc}")))
        finally:
            complete.set()
            output.put((_END, None))

    def chat_stream(
        self, messages: list[dict[str, str]], *, model: str | None = None
    ) -> Iterator[str]:
        model_name = model or self._default_model
        return _SyncStreamIterator(self, messages, model_name)

    async def _probe_health(self, model_name: str) -> bool:
        try:
            response = await self._http.get(
                f"{self._base_url}/api/tags",
                timeout=min(self._timeout, 5.0),
            )
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                return False
            models = payload.get("models")
            if not isinstance(models, list):
                return False
            for item in models:
                if not isinstance(item, dict):
                    continue
                if item.get("model") == model_name or item.get("name") == model_name:
                    return True
            return False
        except Exception:
            return False

    def probe_health(self, *, model: str | None = None) -> bool:
        model_name = model or self._default_model
        try:
            return self._run(lambda: self._probe_health(model_name))
        except (FutureCancelledError, RuntimeError):
            return False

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
        try:
            asyncio.run_coroutine_threadsafe(self._close_async(), self._loop).result()
        finally:
            self._loop.call_soon_threadsafe(self._loop.stop)
            self._thread.join()
