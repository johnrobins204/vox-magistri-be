"""SRD section model for the open5e sections dataset."""

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

SECTIONS_PATH = Path(__file__).resolve().parent / "sections.json"


class Section(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    name: str
    edition: Literal["5e", "5.5e"] | None
    source: str
    publisher: str | None
    third_party: bool
    source_key: str
    parent: str | None
    description: str
