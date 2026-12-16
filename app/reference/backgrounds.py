"""Backgrounds reference catalog model and loader."""

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.reference.loader import load_entries
from app.services.logger import get_logger

logger = get_logger(__name__)

BACKGROUNDS_PATH = Path(__file__).resolve().parent / "backgrounds.json"


class BackgroundBenefit(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    description: str
    type: str


class Background(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    source_key: str
    name: str
    edition: Literal["5e", "5.5e"] | None = None
    source: str = "SRD"
    publisher: str | None = None
    third_party: bool = False
    description: str
    benefits: list[BackgroundBenefit] | None = None


def load_backgrounds(path: Path | str = BACKGROUNDS_PATH) -> list[Background]:
    """Load the backgrounds catalog from a JSON array file. Never raises."""
    return load_entries(path, Background, "backgrounds", logger)
