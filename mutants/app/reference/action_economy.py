"""Immutable 5.5e action-economy catalog and pure lookup index."""

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.reference.loader import load_entries
from app.services.logger import get_logger

logger = get_logger(__name__)

ACTION_ECONOMY_PATH = Path(__file__).resolve().parent / "action_economy.json"


class Activation(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    kind: Literal[
        "move", "action", "bonus", "reaction", "check", "save", "cast", "resource", "free"
    ]
    name: str


class ResourceCost(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    kind: Literal[
        "none",
        "movement",
        "action",
        "bonus",
        "reaction",
        "spell-slot",
        "class-resource",
    ]
    amount: int = Field(default=0, ge=0, le=999)


class CompoundEffect(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    order: int = Field(..., ge=1, le=20)
    kind: str = Field(..., min_length=1, max_length=64)
    target: str | None = Field(default=None, max_length=64)


class ActionEconomyDefinition(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(..., pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    name: str = Field(..., min_length=1, max_length=100)
    edition: Literal["5.5e"]
    category: Literal[
        "move", "action", "bonus", "reaction", "check", "save", "cast", "resource", "end-turn"
    ]
    activation: Activation
    resource_cost: ResourceCost
    resolver: Literal["deterministic", "check", "save", "cast", "resource"]
    compound_effects: list[CompoundEffect] = Field(default_factory=list, max_length=20)
    available: bool = True


class ActionEconomyIndex:
    def __init__(self, entries: list[ActionEconomyDefinition] | None = None) -> None:
        self._entries = {entry.id: entry for entry in (entries or []) if entry.available}

    def lookup(self, definition_id: str) -> ActionEconomyDefinition:
        entry = self._entries.get(definition_id)
        if entry is None:
            raise KeyError(definition_id)
        return entry

    def get(self, definition_id: str) -> ActionEconomyDefinition:
        return self.lookup(definition_id)

    def require(self, definition_id: str) -> ActionEconomyDefinition:
        return self.lookup(definition_id)

    def __getitem__(self, definition_id: str) -> ActionEconomyDefinition:
        return self.lookup(definition_id)


def load_action_economy(path: Path | str = ACTION_ECONOMY_PATH) -> list[ActionEconomyDefinition]:
    return load_entries(path, ActionEconomyDefinition, "action_economy", logger)


def load_action_economy_index() -> ActionEconomyIndex:
    return ActionEconomyIndex(load_action_economy())


__all__ = [
    "ACTION_ECONOMY_PATH",
    "ActionEconomyDefinition",
    "ActionEconomyIndex",
    "Activation",
    "CompoundEffect",
    "ResourceCost",
    "load_action_economy",
    "load_action_economy_index",
]
