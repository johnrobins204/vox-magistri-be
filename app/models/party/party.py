from __future__ import annotations

from typing import Any
from uuid import uuid4

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel
from app.models.inventory.treasure import Treasure


class PartyMember(MutableDomainModel):
    character_id: str = Field(..., min_length=1, max_length=64)
    character_revision: int = Field(default=1, ge=1)
    character_snapshot: dict[str, Any] = Field(default_factory=dict)


class Party(MutableDomainModel):
    id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=64)
    name: str = Field(default="Adventuring Party", min_length=1, max_length=120)
    treasure: Treasure = Field(default_factory=Treasure)
    members: list[PartyMember] = Field(default_factory=list)
    marching_order: list[str] = Field(default_factory=list)
    active_session_id: str | None = None
    notes: str = ""

    @property
    def member_ids(self) -> list[str]:
        return [m.character_id for m in self.members]

    def add_member(
        self,
        character_id: str,
        *,
        character_revision: int = 1,
        character_snapshot: dict[str, Any] | None = None,
    ) -> None:
        if not character_id:
            raise DomainInvariantError("character_id cannot be empty")
        if character_id not in self.member_ids:
            self.members = [
                *self.members,
                PartyMember(
                    character_id=character_id,
                    character_revision=character_revision,
                    character_snapshot=character_snapshot or {},
                ),
            ]
        if character_id not in self.marching_order:
            self.marching_order = [*self.marching_order, character_id]
        self.touch()

    def remove_member(self, character_id: str) -> None:
        self.members = [m for m in self.members if m.character_id != character_id]
        self.marching_order = [cid for cid in self.marching_order if cid != character_id]
        self.touch()

    def set_marching_order(self, ordered_ids: list[str]) -> None:
        known_ids = set(self.member_ids)
        unknown = [cid for cid in ordered_ids if cid not in known_ids]
        if unknown:
            raise DomainInvariantError(
                f"Cannot place non-party members in marching order: {unknown}"
            )
        self.marching_order = list(dict.fromkeys(ordered_ids))
        self.touch()
