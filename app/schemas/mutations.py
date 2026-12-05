from __future__ import annotations

from datetime import datetime
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class _MutationCommand(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    participant_id: str | None = Field(default=None, min_length=1, max_length=64)
    target_id: str | None = Field(default=None, min_length=1, max_length=64)
    target_participant_id: str | None = Field(default=None, min_length=1, max_length=64)

    @model_validator(mode="after")
    def reject_explicit_null_targets(self) -> _MutationCommand:
        if any(
            field in self.model_fields_set
            for field in ("participant_id", "target_id", "target_participant_id")
        ):
            values = [
                getattr(self, field)
                for field in ("participant_id", "target_id", "target_participant_id")
                if field in self.model_fields_set
            ]
            if any(value is None for value in values):
                raise ValueError("participant target cannot be null")
            if sum(value is not None for value in values) > 1:
                raise ValueError("provide one participant target field")
        return self


class DamageCommand(_MutationCommand):
    kind: Literal["damage"] = "damage"
    amount: int = Field(..., gt=0, le=999)


class HealCommand(_MutationCommand):
    kind: Literal["heal"] = "heal"
    amount: int = Field(..., gt=0, le=999)


class TempHpCommand(_MutationCommand):
    kind: Literal["temp_hp"] = "temp_hp"
    amount: int = Field(..., gt=0, le=999)


class AddConditionCommand(_MutationCommand):
    kind: Literal["condition_add"] = "condition_add"
    condition: str = Field(..., min_length=1, max_length=40)


class RemoveConditionCommand(_MutationCommand):
    kind: Literal["condition_remove"] = "condition_remove"
    condition: str = Field(..., min_length=1, max_length=40)


class LevelUpCommand(_MutationCommand):
    kind: Literal["level_up"] = "level_up"
    class_slug: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    subclass_slug: str | None = Field(
        default=None,
        min_length=1,
        max_length=64,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
    )

    @model_validator(mode="after")
    def reject_explicit_nulls(self) -> LevelUpCommand:
        if "subclass_slug" in self.model_fields_set and self.subclass_slug is None:
            raise ValueError("subclass_slug cannot be null")
        return self


CharacterMutation = Annotated[
    DamageCommand
    | HealCommand
    | TempHpCommand
    | AddConditionCommand
    | RemoveConditionCommand
    | LevelUpCommand,
    Field(discriminator="kind"),
]

# Readable aliases for callers that describe these as mutation/command models.
DamageMutation = DamageCommand
HealMutation = HealCommand
TempHpMutation = TempHpCommand
AddConditionMutation = AddConditionCommand
RemoveConditionMutation = RemoveConditionCommand
LevelUpMutation = LevelUpCommand
DamageMutationCommand = DamageCommand
HealMutationCommand = HealCommand
TempHpMutationCommand = TempHpCommand
AddConditionMutationCommand = AddConditionCommand
RemoveConditionMutationCommand = RemoveConditionCommand
LevelUpMutationCommand = LevelUpCommand
CharacterMutationUnion = CharacterMutation
CharacterMutationCommand = CharacterMutation


class MutationAuditRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    timestamp: datetime
    source: str
    command: str
    session_id: str
    target_type: str
    target_id: str
    outcome: str
    reason: str


class CharacterMutationResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    character: dict[str, Any] | None = None
    encounter: dict[str, Any] | None = None
    audit_id: str


class MutationAuditList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    audits: list[MutationAuditRecord]


__all__ = [
    "AddConditionCommand",
    "AddConditionMutation",
    "CharacterMutation",
    "CharacterMutationCommand",
    "CharacterMutationUnion",
    "DamageCommand",
    "DamageMutation",
    "HealCommand",
    "HealMutation",
    "LevelUpCommand",
    "LevelUpMutation",
    "DamageMutationCommand",
    "HealMutationCommand",
    "TempHpMutationCommand",
    "AddConditionMutationCommand",
    "RemoveConditionMutationCommand",
    "LevelUpMutationCommand",
    "RemoveConditionCommand",
    "RemoveConditionMutation",
    "TempHpCommand",
    "TempHpMutation",
    "CharacterMutationResult",
    "MutationAuditRecord",
    "MutationAuditList",
]
