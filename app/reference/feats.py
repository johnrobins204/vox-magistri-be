"""Feat model for the open5e feats dataset."""

from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

FEATS_PATH = Path(__file__).resolve().parent / "feats.jsonl"


class FeatBenefit(BaseModel):
    """Single benefit granted by a feat."""

    model_config = ConfigDict(extra="ignore")

    name: str | None = None
    desc: str
    type: str | None = None


class Feat(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    name: str
    edition: Literal["5e", "5.5e"] | None
    source: str
    publisher: str | None
    third_party: bool
    source_key: str
    type: str | None
    prerequisite: str | None
    description: str
    benefits: list[FeatBenefit]
    document_key: str = ""
    document_version: str | None = None
    residual: dict[str, Any] = Field(default_factory=dict)
