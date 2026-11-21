# app/models/party.py
from dataclasses import dataclass, field
from typing import Any

from app.models.inventory.treasure import Treasure


@dataclass(slots=True)
class PartyMember:
    character_id: str
    character_revision: int
    character_snapshot: dict[str, Any]


@dataclass(slots=True)
class Party:
    treasure: list[Treasure] 
    members: list[PartyMember] = field(default_factory=list)
    

