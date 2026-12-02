from __future__ import annotations

from typing import Any, Self
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.models.conditions import normalize_conditions
from app.type_defs import CombatSide


class CombatParticipant(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=64)
    name: str = Field(..., min_length=1, max_length=60)
    side: CombatSide = CombatSide.HOSTILE
    initiative: int = Field(..., ge=-10, le=99)
    hp_current: int = Field(..., ge=0, le=999)
    hp_max: int = Field(..., ge=1, le=999)
    conditions: list[str] = Field(default_factory=list, max_length=8)
    character_link: bool = False
    order: int = Field(default=0, ge=0)

    @field_validator("conditions", mode="before")
    @classmethod
    def _clean_conditions(cls, value: Any) -> list[str]:
        return normalize_conditions(value)

    @model_validator(mode="after")
    def _validate_hp(self) -> Self:
        if self.hp_current > self.hp_max:
            raise ValueError("hp_current cannot exceed hp_max")
        return self


class EncounterState(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=64)
    active: bool = True
    round: int = Field(default=1, ge=1)
    active_participant_id: str | None = Field(default=None, max_length=64)
    participants: list[CombatParticipant] = Field(max_length=30)

    @model_validator(mode="after")
    def _validate_participants(self) -> Self:
        ids = [participant.id for participant in self.participants]
        if len(ids) != len(set(ids)):
            raise ValueError("participant ids must be unique")
        linked = [participant for participant in self.participants if participant.character_link]
        if len(linked) > 1:
            raise ValueError("only one participant may link to the session character")
        if self.active:
            if not ids:
                raise ValueError("active encounter must have participants")
            if self.active_participant_id not in ids:
                raise ValueError("active_participant_id must identify a participant")
        return self
