from __future__ import annotations

from typing import Any, Self
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.models.action_economy import NPCProfile, ParticipantEconomyState, Ruleset
from app.models.conditions import normalize_conditions
from app.type_defs import CombatSide
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
    npc_profile: NPCProfile | None = Field(default=None)

    @model_validator(mode="after")
    def _validate_resource_owner(self) -> Self:
        if self.character_link:
            if self.npc_profile is not None:
                raise ValueError("linked participants cannot own an NPC resource profile")
        return self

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
    ruleset: Ruleset = "5.5e"
    actor_economies: dict[str, ParticipantEconomyState] = Field(default_factory=dict)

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
            if self.active_participant_id is None:
                self.active_participant_id = ids[0]
            if self.active_participant_id not in ids:
                raise ValueError("active_participant_id must identify a participant")
        missing = [
            participant.id
            for participant in self.participants
            if participant.id not in self.actor_economies
        ]
        for participant_id in missing:
            self.actor_economies[participant_id] = ParticipantEconomyState(
                participant_id=participant_id,
                ruleset=self.ruleset,
            )
        extra = set(self.actor_economies) - set(ids)
        if extra:
            raise ValueError("actor economy ids must identify participants")
        return self
