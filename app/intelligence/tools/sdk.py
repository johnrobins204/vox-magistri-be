# app/intelligence/tools/sdk.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol, runtime_checkable

from app.type_defs import InferenceRole


class ToolError(ValueError):
    """Raised by a tool for bad user input or missing prerequisites."""


@runtime_checkable
class InferenceFacade(Protocol):
    """Curated, predictable inference building blocks for tools."""

    def submit_workflow(
        self,
        workflow: str,
        input_data: dict[str, Any],
        *,
        message_id: str | None = None,
    ) -> Any: ...

    def generate_text(
        self,
        prompt: str,
        *,
        role: InferenceRole,
        message_id: str | None = None,
    ) -> str: ...

    def embed(self, text: str) -> list[float] | None:
        """Fail-soft: returns None if embeddings are unavailable/disabled."""
        ...

    def expand_query(self, question: str) -> str | None:
        """Fail-soft: returns None if expansion fails or is unavailable."""
        ...


@runtime_checkable
class NarrationFacade(Protocol):
    def narrate(
        self,
        args: str,
        *,
        context: dict[str, Any],
    ) -> dict[str, Any]: ...


@runtime_checkable
class ReferenceFacade(Protocol):
    def creatures(self) -> list[Any]: ...
    def weapons(self) -> list[Any]: ...
    def rules(self) -> list[Any]: ...
    def find_creature(self, name: str, edition: str | None = None) -> Any: ...


@runtime_checkable
class CombatFacade(Protocol):
    """Combat/action-economy preflight hook for attack tools."""

    def preflight_attack(self, *, character: Any) -> str | None: ...


@dataclass(frozen=True)
class ToolServices:
    """Subset of core services exposed to tools by ToolService."""

    inference: InferenceFacade | None = None
    narration: NarrationFacade | None = None
    reference: ReferenceFacade | None = None
    combat: CombatFacade | None = None


@dataclass(frozen=True)
class ToolContext:
    """Typed context passed to every tool's run() and optional preflight()."""

    services: ToolServices
    rng: Any = None
    character: Any = None
    encounter: Any = None
    message_id: str | None = None
    intent: Any = None
    # Escape hatch during migration only; remove once all 6 tools are migrated.
    raw: dict[str, Any] | None = None
