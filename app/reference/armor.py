"""Armor model for the open5e armor dataset."""

from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

ARMOR_PATH = Path(__file__).resolve().parent / "armor.jsonl"


class Armor(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    name: str
    edition: Literal["5e", "5.5e"] | None
    source: str
    publisher: str | None
    third_party: bool
    source_key: str
    category: str
    ac_base: int
    ac_add_dexmod: bool
    ac_cap_dexmod: int | None
    grants_stealth_disadvantage: bool
    strength_score_required: int | None
    document_key: str = ""
    document_version: str | None = None
    residual: dict[str, Any] = Field(default_factory=dict)
