# intelligence/client.py
"""
Intelligence client protocol and a small Ollama-backed implementation.

Design goals:
- Keep a simple sync interface: `chat(messages, model=None) -> str` for a full message list
  and `generate(prompt, model=None) -> str` as a one-user-message shortcut.
- Raise IntelligenceError for any transport or response issues.
- Avoid side effects at import time.
"""

from __future__ import annotations

import json
import math
from collections.abc import Iterator
from typing import Protocol

import httpx

from app.services.logger import get_logger

logger = get_logger(__name__)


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


class OllamaClient:
    """
    Minimal Ollama client wrapper.

    Usage:
        client = OllamaClient(settings)
        text = client.generate(prompt)
    """

    def __init__(self, base_url: str, default_model: str, timeout_seconds: float = 30.0):
        self._base_url = base_url.rstrip("/")
        self._default_model = default_model
        self._timeout = timeout_seconds

    def _available_models(self) -> str:
        try:
            resp = httpx.get(f"{self._base_url}/api/tags", timeout=5)
            resp.raise_for_status()
            tags = resp.json().get("models", [])
            return ", ".join(tag.get("model", tag.get("name", "?")) for tag in tags) or "none"
        except Exception:
            return "unknown"

    def chat(self, messages: list[dict[str, str]], *, model: str | None = None) -> str:
        model_name = model or self._default_model
        try:
            resp = httpx.post(
                f"{self._base_url}/api/chat",
                json={
                    "model": model_name,
                    "messages": messages,
                    "stream": False,
                },
                timeout=self._timeout,
            )
            resp.raise_for_status()
            content = resp.json().get("message", {}).get("content")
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

    def embed(self, text: str, *, model: str | None = None) -> list[float]:
        model_name = model or self._default_model
        try:
            resp = httpx.post(
                f"{self._base_url}/api/embed",
                json={"model": model_name, "input": text},
                timeout=self._timeout,
            )
            resp.raise_for_status()
            payload = resp.json()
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

    def chat_stream(
        self, messages: list[dict[str, str]], *, model: str | None = None
    ) -> Iterator[str]:
        model_name = model or self._default_model

        try:
            with httpx.Client(timeout=self._timeout) as client:
                with client.stream(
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

                    for line in response.iter_lines():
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
                                yield content

                    if pending:
                        raise IntelligenceError("Intelligence endpoint returned malformed NDJSON.")
        except IntelligenceError:
            raise
        except httpx.HTTPStatusError as exc:
            detail = exc.response.text or str(exc)
            raise IntelligenceError(f"Intelligence request failed: {detail}") from exc
        except Exception as exc:
            logger.exception("Ollama streaming request failed")
            raise IntelligenceError(f"Intelligence request failed: {exc}") from exc

    def probe_health(self, *, model: str | None = None) -> bool:
        model_name = model or self._default_model
        try:
            resp = httpx.get(
                f"{self._base_url}/api/tags",
                timeout=min(self._timeout, 5.0),
            )
            resp.raise_for_status()
            payload = resp.json()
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
