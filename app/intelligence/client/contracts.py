"""Public protocol and error boundary for intelligence clients."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Protocol

from app.intelligence.client.options import ChatRequestOptions
from app.intelligence.client.responses import ChatResponse


class IntelligenceError(RuntimeError):
    """Raised for any intelligence client errors."""


class IntelligenceClient(Protocol):
    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> str: ...

    def chat_with_metadata(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> ChatResponse: ...

    def generate(
        self,
        prompt: str,
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> str: ...

    def embed(self, text: str, *, model: str | None = None) -> list[float]: ...

    def chat_stream(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        request_options: ChatRequestOptions | None = None,
    ) -> Iterator[str]: ...

    def probe_health(self, *, model: str | None = None) -> bool: ...

    def close(self) -> None: ...
