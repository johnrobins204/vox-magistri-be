from collections.abc import AsyncGenerator
from dataclasses import dataclass
from enum import StrEnum
from typing import TYPE_CHECKING, Any, Protocol, TypedDict, runtime_checkable

if TYPE_CHECKING:
    from app.intelligence.voice_configs.voice_types import VoiceParams
    from app.intelligence.workflows import PlainChatOutput, WorkflowSubmission
    from app.models.action_economy import NPCProfile
    from app.models.character.character import Character
    from app.models.encounter import EncounterState
    from app.repos.turn_commit_helpers import CommittedTurnDisplaySpec, TurnCommitRequest
    from app.schemas.action_economy import ActionEconomyPlan
    from app.schemas.adjudication import AdjudicationOutcome, AdjudicationState
    from app.schemas.turn import TurnDraft, TurnDraftPlan, TurnDraftPreviewResp
    from app.schemas.turn_plan import TurnPlanProposal
    from app.services.action_economy.action_economy_executor import ActionEconomyPreview, PlanRng

MAX_INPUT_CHARS = 4096


class InferenceEventKind(StrEnum):
    TRACE = "trace"
    TOKEN = "token"
    DONE = "done"
    CANCELLED = "cancelled"
    ERROR = "error"


class InferenceRole(StrEnum):
    ADJUDICATION = "adjudication"
    NARRATION = "narration"


class EntityKind(StrEnum):
    NPC = "npc"
    PLACE = "place"
    FACTION = "faction"
    QUEST = "quest"
    ITEM = "item"
    OTHER = "other"


class EntityStatus(StrEnum):
    CANON = "canon"
    PENDING = "pending"
    REJECTED = "rejected"


class MessageKind(StrEnum):
    NARRATIVE = "narrative"
    ADMIN = "admin"


class CombatSide(StrEnum):
    PLAYER = "player"
    ALLY = "ally"
    HOSTILE = "hostile"


@dataclass(frozen=True)
class EntityCreateSpec:
    kind: str = "other"
    aliases: list[str] | None = None
    notes: str = ""
    status: str = "canon"
    session_id: str | None = None
    evidence: dict[str, Any] | None = None


@dataclass(frozen=True)
class TurnDraftUpdateSpec:
    prompt: str | None = None
    plan: dict[str, Any] | None = None
    validation: dict[str, Any] | Any | None = None


@dataclass(frozen=True)
class MessageUpdateSpec:
    content: str | None = None
    canon: bool | None = None
    meta: dict[str, Any] | None = None
    reason: str = "edit"


class WorldStore(Protocol):
    def create_entity(
        self,
        *,
        name: str,
        spec: EntityCreateSpec | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    def get_entity(self, entity_id: str) -> dict[str, Any]: ...
    def list_entities(
        self,
        session_id: str | None = None,
        *,
        status: str | None = None,
        kind: str | None = None,
    ) -> list[dict[str, Any]]: ...
    def update_entity(self, entity_id: str, changes: dict[str, Any]) -> dict[str, Any]: ...
    def delete_entity(self, entity_id: str) -> None: ...
    def create_note(self, *, session_id: str, title: str, content: str = "") -> dict[str, Any]: ...
    def get_note(self, note_id: str) -> dict[str, Any]: ...
    def list_notes(self, session_id: str) -> list[dict[str, Any]]: ...
    def update_note(self, note_id: str, changes: dict[str, Any]) -> dict[str, Any]: ...
    def delete_note(self, note_id: str) -> None: ...


class SessionStore(Protocol):
    def get_session(self, session_id: str) -> list[dict[str, Any]] | None: ...
    def create_session(
        self,
        session_id: str,
        character: dict[str, object] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None: ...
    def get_campaign_setup(self, session_id: str) -> dict[str, Any] | None: ...
    def get_character(self, session_id: str) -> dict[str, Any] | None: ...
    def get_character_by_id(self, character_id: str) -> dict[str, Any]: ...
    def list_characters(self) -> list[dict[str, Any]]: ...
    def create_character(self, character: dict[str, object]) -> dict[str, Any]: ...
    def update_character(
        self,
        character_id: str,
        character: dict[str, object],
    ) -> dict[str, Any]: ...
    def delete_character(self, character_id: str) -> None: ...
    def get_encounter(self, session_id: str) -> dict[str, Any] | None: ...
    def save_encounter(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None: ...
    def commit_mutation(
        self,
        session_id: str,
        *,
        character: dict[str, object] | None | object = ...,
        encounter: dict[str, Any] | None | object = ...,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def save_mutation_result(
        self,
        session_id: str,
        *,
        character: dict[str, object] | None | object = ...,
        encounter: dict[str, Any] | None | object = ...,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def list_mutation_audit(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]: ...
    def get_turn_draft(
        self, session_id: str, draft_id: str | None = None
    ) -> dict[str, Any] | None: ...
    def start_turn_draft(
        self,
        session_id: str,
        draft: dict[str, Any] | Any | None = None,
        *,
        prompt: str = "",
        plan: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def update_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        spec: TurnDraftUpdateSpec | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    def cancel_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> dict[str, Any]: ...
    def commit_turn(
        self,
        session_id: str,
        request: "TurnCommitRequest | None" = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    def get_committed_turn(
        self,
        session_id: str,
        turn_identity: str,
    ) -> dict[str, Any] | None: ...
    def list_committed_turns(self, session_id: str) -> list[dict[str, Any]]: ...
    def save_committed_turn_display(
        self,
        session_id: str,
        turn_identity: str,
        display: "CommittedTurnDisplaySpec | None" = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    def get_committed_turn_display(
        self, session_id: str, turn_identity: str
    ) -> dict[str, Any] | None: ...
    def create_message(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]: ...
    def get_message(self, session_id: str, message_id: str) -> dict[str, Any] | None: ...
    def get_by_client_id(
        self, session_id: str, client_message_id: str
    ) -> dict[str, Any] | None: ...
    def list_messages(self, session_id: str) -> list[dict[str, Any]]: ...
    def update_message_status(
        self, session_id: str, message_id: str, status: str, meta: dict[str, Any] | None = None
    ) -> None: ...
    def update_message(
        self,
        session_id: str,
        message_id: str,
        spec: MessageUpdateSpec | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...


class TurnWorkflowDisplayStoreProtocol(Protocol):
    def get_character(self, session_id: str) -> dict[str, Any] | None: ...
    def get_encounter(self, session_id: str) -> dict[str, Any] | None: ...
    def save_committed_turn_display(
        self,
        session_id: str,
        turn_identity: str,
        display: "CommittedTurnDisplaySpec | None" = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...


class InferenceService(Protocol):
    def enqueue(
        self, *, session_id: str, message_id: str, prompt: str, store: SessionStore
    ) -> bool: ...
    def cancel(self, message_id: str) -> bool: ...
    def subscribe(self, message_id: str, *, include_traces: bool = False) -> Any: ...
    def unsubscribe(self, message_id: str, subscription: Any) -> None: ...
    def validate_token(self, token: str) -> bool: ...
    def queue_position(self, message_id: str) -> int | None: ...
    def estimate_wait(self, message_id: str) -> float | None: ...
    def resolve_profile(
        self,
        role: InferenceRole = InferenceRole.NARRATION,
        request_options: Any | None = None,
    ) -> Any: ...
    def generate(
        self,
        prompt: str,
        *,
        role: InferenceRole = InferenceRole.NARRATION,
        request_options: Any | None = None,
    ) -> str: ...
    def submit_workflow(
        self,
        submission: "WorkflowSubmission",
        *,
        message_id: str | None = None,
        role: InferenceRole = InferenceRole.NARRATION,
        request_options: Any | None = None,
    ) -> "PlainChatOutput": ...
    def embed(self, text: str, *, model: str | None = None) -> list[float]: ...
    def probe_health(self) -> bool: ...
    async def generate_tokens(
        self,
        *,
        prompt: str,
        session_id: str | None,
        message_id: str,
        role: InferenceRole = InferenceRole.NARRATION,
        request_options: Any | None = None,
    ) -> AsyncGenerator[str]: ...
    @property
    def model_loaded(self) -> bool: ...
    async def shutdown(self) -> None: ...


class ToolServiceProtocol(Protocol):
    def invoke(
        self,
        name: str,
        args: str = "",
        context: dict[str, Any] | None = None,
        *,
        client_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def preflight(
        self,
        name: str,
        args: str = "",
        context: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def list_tools(self) -> dict[str, str]: ...


class EncounterServiceProtocol(Protocol):
    def advance(self, session_id: str) -> dict[str, Any]: ...


class DiceRngProtocol(Protocol):
    def randint(self, a: int, b: int) -> int: ...


class TurnPreviewCollaboratorProtocol(Protocol):
    def prepare_plan(
        self,
        session_id: str,
        plan: "ActionEconomyPlan",
    ) -> "ActionEconomyPreview": ...


@runtime_checkable
class TurnPlanGuideProtocol(Protocol):
    def plan(self, intent: str, *, message_id: str | None = None) -> "TurnPlanProposal": ...


@runtime_checkable
class TurnDraftLifecycleProtocol(Protocol):
    def start_turn(
        self,
        session_id: str,
        prompt: str = "",
        plan: "TurnDraftPlan | dict[str, Any] | None" = None,
    ) -> "TurnDraft": ...
    def update_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        prompt: str | None = None,
        plan: "TurnDraftPlan | dict[str, Any] | None" = None,
    ) -> "TurnDraft": ...
    def preview(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> "TurnDraftPreviewResp": ...
    def record_interview_error(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        message: str,
        code: str = "interview_error",
    ) -> None: ...
    def cancel_turn(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> "TurnDraft": ...
    def restart_turn(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> "TurnDraft": ...
    def lock_commit(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> "TurnDraft": ...


@dataclass(frozen=True)
class ActionEconomyPreviewOptions:
    character: "Character | None" = None
    npc_profile: "NPCProfile | None" = None
    rng: "PlanRng | None" = None
    resolve: bool = True
    advantage: bool = False
    disadvantage: bool = False


@dataclass(frozen=True)
class ActionEconomyCommitOptions:
    character: "Character | None" = None
    npc_profile: "NPCProfile | None" = None
    rng: "PlanRng | None" = None
    pending_effects: list[dict[str, object]] | None = None


@runtime_checkable
class ActionEconomyProtocol(Protocol):
    def prepare_plan(
        self,
        session_id: str,
        plan: "ActionEconomyPlan",
    ) -> "ActionEconomyPreview": ...
    def preview(
        self,
        plan: "ActionEconomyPlan",
        encounter: "EncounterState",
        options: ActionEconomyPreviewOptions | None = None,
        **kwargs: Any,
    ) -> "ActionEconomyPreview": ...
    def prepare_commit(
        self,
        plan: "ActionEconomyPlan",
        encounter: "EncounterState",
        options: ActionEconomyCommitOptions | None = None,
        **kwargs: Any,
    ) -> "ActionEconomyPreview": ...
    def commit_step(
        self,
        session_id: str,
        plan: "ActionEconomyPlan",
        *,
        source: str = "rest",
        rng: "PlanRng | None" = None,
        pending_effect: dict[str, object] | None = None,
    ) -> dict[str, Any]: ...


class AdjudicationNarratorProtocol(Protocol):
    narration: str


class AdjudicationPipelineResultProtocol(Protocol):
    adjudication: "AdjudicationOutcome"
    narrator: AdjudicationNarratorProtocol
    fallbacks: list[str]
    metadata: dict[str, Any]


class AdjudicationPipelineProtocol(Protocol):
    def run(
        self,
        state: "AdjudicationState",
        voice: "VoiceParams | None" = None,
    ) -> AdjudicationPipelineResultProtocol: ...


class TurnWorkflowProtocol(Protocol):
    def commit_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> dict[str, Any]: ...


class NarrateToolContext(TypedDict, total=False):
    inference: InferenceService
    store: SessionStore
    world_store: WorldStore
    repos: dict[str, Any]
    session_id: str
    message_id: str
    recent_turns: list[dict[str, Any]]
    messages: list[dict[str, Any]]
    adjudication_pipeline: AdjudicationPipelineProtocol


class NarrateToolResult(TypedDict):
    text: str
    meta: dict[str, Any]


@dataclass(frozen=True)
class MessageRevisionSpec:
    content: str | None = None
    canon: bool | None = None
    meta: dict[str, Any] | None = None
    reason: str = ""
    now: str = ""
