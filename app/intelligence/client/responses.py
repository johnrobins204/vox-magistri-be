"""Typed, immutable response dataclasses for Ollama chat endpoints."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChatResponseMetadata:
    """Optional timing and token metadata returned by Ollama /api/chat."""

    model: str | None = None
    created_at: str | None = None
    done: bool | None = None
    done_reason: str | None = None
    total_duration_ns: int | None = None
    load_duration_ns: int | None = None
    prompt_eval_count: int | None = None
    prompt_eval_duration_ns: int | None = None
    eval_count: int | None = None
    eval_duration_ns: int | None = None


@dataclass(frozen=True)
class ChatResponse:
    """Full non-streaming /api/chat result with extracted text and metadata."""

    content: str
    metadata: ChatResponseMetadata
