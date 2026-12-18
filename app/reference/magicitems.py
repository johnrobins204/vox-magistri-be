"""Magic item model for the open5e magicitems dataset."""

from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

MAGICITEMS_PATH = Path(__file__).resolve().parent / "magicitems.jsonl"


class MagicItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    name: str
    edition: Literal["5e", "5.5e"] | None
    source: str
    publisher: str | None
    third_party: bool
    source_key: str
    type: str | None
    rarity: str | None
    requires_attunement: bool
    attunement_detail: str | None
    description: str
    document_key: str = ""
    document_version: str | None = None
    residual: dict[str, Any] = Field(default_factory=dict)
