from __future__ import annotations

from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class DomainInvariantError(ValueError):
    """Raised when a domain mutation violates a game or state invariant."""


class MutableDomainModel(BaseModel):
    """Base model for live, mutable domain entities (ADR-0008, ADR-0018)."""

    model_config = ConfigDict(
        validate_assignment=True,
        revalidate_instances="always",
        extra="forbid",
        str_strip_whitespace=True,
        use_enum_values=False,
    )

    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    def touch(self) -> None:
        self.updated_at = datetime.now(UTC)