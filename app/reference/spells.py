"""Spell model for the open5e spells dataset."""

from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

SPELLS_PATH = Path(__file__).resolve().parent / "spells.jsonl"


class Spell(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    name: str
    edition: Literal["5e", "5.5e"] | None
    source: str
    publisher: str | None
    third_party: bool
    source_key: str
    level: int
    school: str | None
    classes: list[str]
    casting_time: str
    range: int | float | None
    range_text: str
    range_unit: str | None
    duration: str
    concentration: bool
    ritual: bool
    verbal: bool
    somatic: bool
    material: bool
    material_specified: str
    saving_throw_ability: str | None
    attack_roll: bool
    damage_roll: str
    damage_types: list[str]
    description: str
    higher_level: str
    document_key: str = ""
    document_version: str | None = None
    residual: dict[str, Any] = Field(default_factory=dict)
