from __future__ import annotations

from typing import Annotated, Any, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    StringConstraints,
    constr,
    model_validator,
)

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.reference.backgrounds import Background
from app.reference.catalogs import CatalogInventory, CatalogPage, CatalogReconciliation
from app.reference.classes import ClassCatalogEntry
from app.reference.creatures import Creature
from app.reference.rules import Rule
from app.reference.species import Species
from app.reference.weapons import Weapon
from app.schemas.common import UtcDatetime

# ============================================================
# Existing Models (Preserved Exactly As-Is)
# ============================================================


class AboutMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid")

    application_name: str
    application_version: str
    ollama_active_model: str
    ollama_verifier_model: str
    python_version: str | None
    fastapi_version: str | None
    pydantic_version: str | None
    react_version: str | None
    vite_version: str | None


class SessionCreateResp(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"session_id": "b3f1c2d4-...", "capabilities": {"streaming": True}}
        }
    )

    session_id: str = Field(..., description="Server-generated session identifier")
    capabilities: dict[str, Any] = Field(
        default_factory=dict, description="Capabilities supported by this session"
    )


CONDITION_STR = Annotated[str, StringConstraints(strip_whitespace=True, max_length=40)]


class EncounterParticipantIn(CombatParticipant):
    """Canonical encounter-participant request shape."""


class EncounterCreateReq(BaseModel):
    model_config = ConfigDict(extra="forbid")

    participants: list[EncounterParticipantIn] = Field(min_length=1, max_length=30)


class EncounterParticipantUpdateReq(BaseModel):
    model_config = ConfigDict(extra="forbid")

    hp_current: int | None = Field(default=None, ge=0, le=999)
    conditions: list[CONDITION_STR] | None = Field(default=None, max_length=8)

    @model_validator(mode="after")
    def _reject_explicit_nulls(self) -> Self:
        if any(getattr(self, field) is None for field in self.model_fields_set):
            raise ValueError("encounter update values cannot be null")
        return self


class EncounterResp(EncounterState):
    """Canonical encounter response shape."""


class CharacterIn(Character):
    """Canonical session-character request shape."""


UUID_LIKE_ID = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=64, pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]*$"
    ),
]


class CampaignSetupIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    prompt: str = Field(..., min_length=1, max_length=8000)
    selected_entity_ids: list[UUID_LIKE_ID] = Field(default_factory=list, max_length=12)

    @model_validator(mode="after")
    def _reject_duplicate_ids(self) -> Self:
        if len(set(self.selected_entity_ids)) != len(self.selected_entity_ids):
            raise ValueError("selected_entity_ids must contain unique items")
        return self


class CampaignPromptSuggestionReq(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    brief: str | None = Field(None, max_length=4000)
    character: CharacterIn | None = None
    selected_entity_ids: list[UUID_LIKE_ID] = Field(default_factory=list, max_length=12)

    @model_validator(mode="after")
    def _reject_duplicate_ids(self) -> Self:
        if len(set(self.selected_entity_ids)) != len(self.selected_entity_ids):
            raise ValueError("selected_entity_ids must contain unique items")
        return self


class CampaignPromptSuggestionResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    prompt: str = Field(..., min_length=1, max_length=8000)


class SessionCreateReq(BaseModel):
    model_config = ConfigDict(extra="forbid")

    character: CharacterIn | None = None
    campaign_setup: CampaignSetupIn | None = None


ContentStr = constr(min_length=1, max_length=16384)


class MessageCreateReq(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "client_message_id": "client-123",
                "role": "user",
                "content": "Describe a goblin ambush in two sentences.",
                "meta": {"tone": "grimdark"},
                "narrative_only": False,
            }
        }
    )

    client_message_id: str | None = Field(
        None, description="Optional client-provided id for idempotency"
    )
    role: str | None = Field("user", description="Role of the author (user/system/assistant)")
    content: str = Field(
        ..., min_length=1, max_length=16384, description="Message text/prompt to be processed"
    )
    meta: dict[str, Any] | None = Field(None, description="Optional structured metadata")
    narrative_only: bool = Field(
        False,
        description="Ask for a narrative-only reply; stored server-side as meta.narrative_only",
    )


class MessageUpdateReq(BaseModel):
    model_config = ConfigDict(extra="forbid")

    content: str | None = Field(
        None, min_length=1, description="Replacement text (assistant replies only)"
    )
    canon: bool | None = Field(None, description="Set false to mark a message not canon")


class MessageResp(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "a1b2c3d4-...",
                "client_message_id": "client-123",
                "role": "assistant",
                "content": "A band of goblins springs from the underbrush...",
                "status": "completed",
                "meta": {"length_tokens": 42},
                "created_at": "2026-09-26T12:34:56Z",
                "updated_at": "2026-09-26T12:35:10Z",
            }
        }
    )

    id: str = Field(..., description="Server-generated message id")
    client_message_id: str | None = Field(None, description="Client id if provided")
    role: str | None = Field(None, description="Role of the author")
    content: str | None = Field(None, description="Final or partial content")
    status: str = Field(..., description="Message status: queued|running|completed|error|cancelled")
    meta: dict[str, Any] | None = Field(None, description="Optional structured metadata")
    created_at: UtcDatetime | None = Field(None, description="Creation timestamp (UTC)")
    updated_at: UtcDatetime | None = Field(None, description="Last update timestamp (UTC)")
    canon: bool = Field(True, description="False when the message is marked not canon")


class MessageStatusResp(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "message_id": "a1b2c3d4-...",
                "status": "queued",
                "meta": {"priority": "normal"},
                "queue_position": 3,
                "estimated_wait_seconds": 12.5,
            }
        }
    )

    message_id: str = Field(..., description="Server-generated message id")
    status: str = Field(..., description="Message status: queued|running|completed|error|cancelled")
    meta: dict[str, Any] | None = Field(None, description="Optional structured metadata")
    queue_position: int | None = Field(None, description="Best-effort queue position")
    estimated_wait_seconds: float | None = Field(None, description="Best-effort ETA in seconds")


class MessageSubmitResp(BaseModel):
    message_id: str = Field(..., description="Server-generated message id")
    status: str = Field(..., description="Submission status")
    queue_position: int | None = Field(None, description="Best-effort queue position")


class MessageQueueFullResp(BaseModel):
    message_id: str = Field(..., description="Stored message id")
    status: str = Field(..., description="Queue-full status")
    retry_after: int = Field(..., description="Retry delay in seconds")


class MessageCancelResp(BaseModel):
    message_id: str = Field(..., description="Server-generated message id")
    status: str = Field(..., description="Resulting message status")
    cancelled: bool = Field(..., description="Whether cancellation was recorded")


class MessageListResp(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "messages": [
                    {
                        "id": "a1b2c3d4-...",
                        "client_message_id": "client-123",
                        "role": "assistant",
                        "content": "A band of goblins springs from the underbrush...",
                        "status": "completed",
                        "meta": {"length_tokens": 42},
                        "created_at": "2026-09-26T12:34:56Z",
                        "updated_at": "2026-09-26T12:35:10Z",
                    }
                ],
                "next_cursor": None,
                "total": 1,
            }
        }
    )

    messages: list[MessageResp]
    next_cursor: str | None = Field(None, description="Cursor for next page (opaque)")
    total: int | None = Field(None, description="Optional total count (if available)")


# ============================================================
# Additive Models for MVP Intelligence Layer Exposure
# ============================================================


class ToolInfo(BaseModel):
    """Metadata for a discovered tool."""

    name: str = Field(..., description="Tool name")
    module: str | None = Field(None, description="Module path where the tool is defined")
    description: str = Field("", description="One-line, user-facing summary of the tool")


class ToolListResp(BaseModel):
    """List of available tools."""

    tools: list[ToolInfo]

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "tools": [
                    {
                        "name": "narrate",
                        "module": "intelligence.tools.narrate",
                        "description": "Narrate the scene in the DM's voice.",
                    },
                    {
                        "name": "summon",
                        "module": "intelligence.tools.summon",
                        "description": "Summon a creature into the scene.",
                    },
                ]
            }
        }
    )


class ToolInvokeReq(BaseModel):
    """Request to invoke a tool."""

    model_config = ConfigDict(extra="forbid")

    args: str = Field(..., description="Arguments passed to the tool")


class ToolInvokeResp(BaseModel):
    """Response from a tool invocation."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "text": "The tavern is dimly lit, filled with the scent of oak and ale.",
                "meta": {"source": "narrate"},
                "error": None,
            }
        }
    )

    text: str | None = Field(None, description="Tool output text")
    meta: dict[str, Any] | None = Field(None, description="Optional metadata")
    error: str | None = Field(None, description="Error message if invocation failed")


class IntelligenceStatusResp(BaseModel):
    """Status of inference/model layer."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "model_loaded": True,
                "queue_position": 2,
                "estimated_wait_seconds": 8.4,
            }
        }
    )

    model_loaded: bool = Field(..., description="Whether the model is loaded")
    queue_position: int | None = Field(None, description="Current queue position")
    estimated_wait_seconds: float | None = Field(None, description="Estimated wait time")


class SessionSnapshotResp(BaseModel):
    """Snapshot of a session (same message shape as the REST list)."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "session_id": "b3f1c2d4-...",
                "entries": [],
                "snapshot_at": 1695841234.567,
            }
        }
    )

    session_id: str
    entries: list[MessageResp]
    snapshot_at: float


# ============================================================
# Reference Data (SPEC-0011, PAT-ARCH-005 envelope)
# ============================================================


class ReferenceCatalogPageResp(CatalogPage):
    """Typed paged envelope shared by all generated reference datasets."""


class ReferenceCatalogInventoryResp(CatalogInventory):
    """Sanitized generated catalog inventory."""


class ReferenceCatalogReconciliationResp(CatalogReconciliation):
    """Runtime-accessible generated reconciliation evidence."""


class CreatureNarrativeAuditResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    forbidden_hits: list[str]
    mechanics_leaks: list[str]
    second_person_hits: list[str]


class CreatureNarrativeMessageResp(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: str
    content: str


class _CreatureNarrativeRespBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    debug_enabled: bool
    document_key: str | None
    document_version: str | None
    id: str
    name: str
    publisher: str | None
    source: str | None
    source_file: str | None = None
    source_key: str
    state: str


class CreatureNarrativeCleanResp(_CreatureNarrativeRespBase):
    state: Literal["clean"]
    audit: CreatureNarrativeAuditResp
    model: str
    messages: list[CreatureNarrativeMessageResp]
    narrative: str
    source_file: str
    template: str


class CreatureNarrativeNeedsReviewResp(_CreatureNarrativeRespBase):
    state: Literal["needs_review"]
    evidence: CreatureNarrativeAuditResp
    model: str
    reason: str
    source_file: str
    template: str


class CreatureNarrativeUnavailableResp(_CreatureNarrativeRespBase):
    state: Literal["unavailable"]
    evidence: dict[str, Any]
    reason: str


CreatureNarrativeVariant = Annotated[
    CreatureNarrativeCleanResp
    | CreatureNarrativeNeedsReviewResp
    | CreatureNarrativeUnavailableResp,
    Field(discriminator="state"),
]


class CreatureNarrativeResp(RootModel[CreatureNarrativeVariant]):
    """Discriminated audited creature-narrative read contract."""


class BackgroundListResp(BaseModel):
    """Read-only backgrounds catalog envelope."""

    model_config = ConfigDict(extra="forbid")

    backgrounds: list[Background]


class SpeciesListResp(BaseModel):
    """Read-only species catalog envelope."""

    model_config = ConfigDict(extra="forbid")

    species: list[Species]


class WeaponListResp(BaseModel):
    """Read-only weapons catalog envelope."""

    model_config = ConfigDict(extra="forbid")

    weapons: list[Weapon]


class RuleListResp(BaseModel):
    """Read-only rules catalog envelope."""

    model_config = ConfigDict(extra="forbid")

    rules: list[Rule]


class CreatureListResp(BaseModel):
    """Read-only creature catalog envelope."""

    model_config = ConfigDict(extra="forbid")

    creatures: list[Creature]


class ClassesListResp(BaseModel):
    """Read-only class and subclass catalog envelope."""

    model_config = ConfigDict(extra="forbid")

    classes: list[ClassCatalogEntry]
