"""Ollama-backed implementation of IntelligenceClient."""

from __future__ import annotations

import asyncio
import json
import threading
from collections.abc import Iterator
from concurrent.futures import CancelledError as FutureCancelledError
from http import HTTPStatus

import httpx

from app.intelligence.client.contracts import IntelligenceError
from app.intelligence.client.options import ChatRequestOptions
from app.intelligence.client.payloads import (
    extract_chat_response,
    extract_embedding,
    format_available_models,
    has_model,
)
from app.intelligence.client.responses import ChatResponse
from app.intelligence.client.runtime import _AsyncHttpRuntime, _RuntimeClosedError
from app.intelligence.client.sync_stream import (
    _END,
    _ERROR,
    _TOKEN,
    StreamQueue,
    _SyncStreamIterator,
)
from app.intelligence.streaming import StreamProtocolError, decode_stream_payload
from app.services.logger import get_logger

logger = get_logger(__name__)

_DEFAULT_TIMEOUT_SECONDS = 30.0
_DEFAULT_CONNECT_TIMEOUT_SECONDS = 5.0
_DEFAULT_PROBE_TIMEOUT_SECONDS = 5.0
_DEFAULT_STREAM_TIMEOUT_SECONDS = 120.0
_DEFAULT_SHUTDOWN_TIMEOUT_SECONDS = 5.0


def _format_not_found_detail(model_name: str, available: str) -> str:
    return f"model '{model_name}' not found. Available: {available}"


class OllamaClient:
    """Ollama wrapper with one long-lived pooled AsyncClient."""

    def __init__(
        self,
        base_url: str,
        default_model: str,
        timeout_seconds: float = _DEFAULT_TIMEOUT_SECONDS,
        *,
        connect_timeout_seconds: float = _DEFAULT_CONNECT_TIMEOUT_SECONDS,
        probe_timeout_seconds: float = _DEFAULT_PROBE_TIMEOUT_SECONDS,
        stream_timeout_seconds: float = _DEFAULT_STREAM_TIMEOUT_SECONDS,
        shutdown_timeout_seconds: float = _DEFAULT_SHUTDOWN_TIMEOUT_SECONDS,
    ):
        cleaned_url = base_url.strip().rstrip("/")
        cleaned_model = default_model.strip()
        if not cleaned_url:
            raise ValueError("base_url must not be empty.")
        if not cleaned_model:
            raise ValueError("default_model must not be empty.")
        if timeout_seconds <= 0 or probe_timeout_seconds <= 0 or stream_timeout_seconds <= 0:
            raise ValueError("Ollama client timeouts must be positive.")

        self._base_url = cleaned_url
        self._default_model = cleaned_model
        self._timeout = timeout_seconds
        self._probe_timeout = min(timeout_seconds, probe_timeout_seconds)
        self._stream_timeout = stream_timeout_seconds
        self._shutdown_timeout = shutdown_timeout_seconds
        self._runtime = _AsyncHttpRuntime(
            timeout_seconds,
            connect_timeout_seconds=connect_timeout_seconds,
            shutdown_timeout_seconds=shutdown_timeout_seconds,
        )

    def __enter__(self) -> OllamaClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def _resolve_model(self, model: str | None) -> str:
        return (model or "").strip() or self._default_model

    async def _available_models_async(self) -> str:
        try:
            response = await self._runtime.get(
                f"{self._base_url}/api/tags", timeout=self._probe_timeout
            )
            response.raise_for_status()
            return format_available_models(response.json())
        except (httpx.HTTPError, json.JSONDecodeError, AttributeError, TypeError, ValueError):
            return "unknown"

    def _available_models(self) -> str:
        try:
            return self._runtime.run(self._available_models_async)
        except (FutureCancelledError, RuntimeError):
            return "unknown"

    async def _chat(
        self,
        messages: list[dict[str, str]],
        model_name: str,
        request_options: ChatRequestOptions | None = None,
    ) -> httpx.Response:
        body: dict[str, object] = {
            "model": model_name,
            "messages": messages,
            "stream": False,
            "think": False,
        }
        if request_options is not None:
            body.update(request_options.to_payload())
        return await self._runtime.post(
            f"{self._base_url}/api/chat",
            json=body,
            timeout=self._timeout,
        )

    def chat_with_metadata(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> ChatResponse:
        model_name = self._resolve_model(model)
        try:
            response = self._runtime.run(
                lambda: self._chat(messages, model_name, request_options)
            )
            response.raise_for_status()
            return extract_chat_response(response.json())
        except _RuntimeClosedError as exc:
            raise IntelligenceError(f"Intelligence request failed: {exc}") from exc
        except IntelligenceError:
            raise
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == HTTPStatus.NOT_FOUND:
                detail = _format_not_found_detail(model_name, self._available_models())
            else:
                detail = exc.response.text or str(exc)
            logger.error("Ollama HTTP error: %s", detail)
            raise IntelligenceError(f"Intelligence request failed: {detail}") from exc
        except Exception as exc:
            logger.exception("Ollama request failed")
            raise IntelligenceError(f"Intelligence request failed: {exc}") from exc

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> str:
        return self.chat_with_metadata(
            messages, model=model, request_options=request_options
        ).content

    def generate(
        self,
        prompt: str,
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> str:
        if request_options is None:
            return self.chat([{"role": "user", "content": prompt}], model=model)
        return self.chat(
            [{"role": "user", "content": prompt}],
            model=model,
            request_options=request_options,
        )

    async def _embed(self, text: str, model_name: str) -> object:
        response = await self._runtime.post(
            f"{self._base_url}/api/embed",
            json={"model": model_name, "input": text},
            timeout=self._timeout,
        )
        response.raise_for_status()
        return response.json()

    def embed(self, text: str, *, model: str | None = None) -> list[float]:
        model_name = self._resolve_model(model)
        try:
            payload = self._runtime.run(lambda: self._embed(text, model_name))
        except _RuntimeClosedError as exc:
            raise IntelligenceError(f"Embedding request failed: {exc}") from exc
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == HTTPStatus.NOT_FOUND:
                detail = _format_not_found_detail(model_name, self._available_models())
            else:
                detail = exc.response.text or f"HTTP {exc.response.status_code}"
            logger.error("Ollama embed HTTP error", extra={"status": exc.response.status_code})
            raise IntelligenceError(f"Embedding request failed: {detail}") from exc
        except Exception as exc:
            logger.warning("Ollama embed request failed", extra={"error_type": type(exc).__name__})
            raise IntelligenceError("Embedding request failed.") from exc
        return extract_embedding(payload)

    async def _stream_chat(
        self,
        messages: list[dict[str, str]],
        model_name: str,
        output: StreamQueue,
        started: threading.Event,
        complete: threading.Event,
        request_options: ChatRequestOptions | None = None,
    ) -> None:
        started.set()
        body: dict[str, object] = {
            "model": model_name,
            "messages": messages,
            "stream": True,
        }
        if request_options is not None:
            body.update(request_options.to_payload())
        try:
            async with asyncio.timeout(self._stream_timeout):
                async with self._runtime.stream(
                    "POST",
                    f"{self._base_url}/api/chat",
                    json=body,
                    timeout=self._timeout,
                ) as response:
                    response.raise_for_status()
                    await self._consume_stream(response, output)
        except TimeoutError:
            output.put(
                (
                    _ERROR,
                    IntelligenceError(
                        f"Intelligence stream timed out after {self._stream_timeout}s."
                    ),
                )
            )
        except StreamProtocolError as exc:
            output.put((_ERROR, IntelligenceError(str(exc))))
        except IntelligenceError as exc:
            output.put((_ERROR, exc))
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == HTTPStatus.NOT_FOUND:
                detail = _format_not_found_detail(
                    model_name, await self._available_models_async()
                )
            else:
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

    async def _consume_stream(self, response: httpx.Response, output: StreamQueue) -> None:
        pending = ""
        async for line in response.aiter_lines():
            if line is None:
                continue
            text = str(line)
            if not text:
                continue
            decoded = decode_stream_payload(pending, text)
            pending = decoded.pending
            for token in decoded.tokens:
                output.put((_TOKEN, token))
            if decoded.done:
                return
        if pending:
            raise IntelligenceError("Intelligence endpoint returned malformed NDJSON.")
        raise IntelligenceError("Intelligence stream ended before completion.")

    def chat_stream(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> Iterator[str]:
        model_name = self._resolve_model(model)
        try:
            return _SyncStreamIterator(
                self._runtime.submit,
                lambda output, started, complete: self._stream_chat(
                    messages, model_name, output, started, complete, request_options
                ),
                close_wait_seconds=self._shutdown_timeout,
            )
        except _RuntimeClosedError as exc:
            raise IntelligenceError(f"Intelligence request failed: {exc}") from exc

    async def _probe_health(self, model_name: str) -> bool:
        try:
            response = await self._runtime.get(
                f"{self._base_url}/api/tags",
                timeout=self._probe_timeout,
            )
            response.raise_for_status()
            available = has_model(response.json(), model_name)
            if not available:
                logger.debug("ollama.health_probe_model_missing", extra={"model": model_name})
            return available
        except (httpx.HTTPError, json.JSONDecodeError, AttributeError, TypeError, ValueError) as exc:
            logger.debug(
                "ollama.health_probe_failed",
                extra={"error_type": type(exc).__name__},
            )
            return False

    def probe_health(self, *, model: str | None = None) -> bool:
        model_name = self._resolve_model(model)
        try:
            return self._runtime.run(lambda: self._probe_health(model_name))
        except (FutureCancelledError, RuntimeError):
            return False

    def close(self) -> None:
        """Close the pool and stop the private I/O loop. Safe to call repeatedly."""
        self._runtime.close()
