# app/type_defs.py
from collections.abc import AsyncGenerator
from enum import StrEnum
from typing import Any, Protocol


class InferenceEventKind(StrEnum):
    TOKEN = "token"
    DONE = "done"
    CANCELLED = "cancelled"
    ERROR = "error"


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


class WorldStore(Protocol):
    def create_entity(
        self,
        *,
        name: str,
        kind: str = "other",
        aliases: list[str] | None = None,
        notes: str = "",
        status: str = "canon",
        session_id: str | None = None,
        evidence: dict[str, Any] | None = None,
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
    def create_session(self, session_id: str, character: dict[str, Any] | None = None) -> None: ...
    def get_character(self, session_id: str) -> dict[str, Any] | None: ...
    def get_encounter(self, session_id: str) -> dict[str, Any] | None: ...
    def save_encounter(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
        *,
        sync_character: bool = False,
    ) -> dict[str, Any] | None: ...
    def commit_mutation(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = ...,
        encounter: dict[str, Any] | None | object = ...,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def save_mutation_result(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = ...,
        encounter: dict[str, Any] | None | object = ...,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...
    def list_mutation_audit(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]: ...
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
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]: ...


class InferenceService(Protocol):
    def enqueue(
        self, *, session_id: str, message_id: str, prompt: str, store: SessionStore
    ) -> bool: ...
    def cancel(self, message_id: str) -> bool: ...
    def subscribe(self, message_id: str) -> Any: ...
    def unsubscribe(self, message_id: str, subscription: Any) -> None: ...
    def validate_token(self, token: str) -> bool: ...
    def queue_position(self, message_id: str) -> int | None: ...
    def estimate_wait(self, message_id: str) -> float | None: ...
    def generate(self, prompt: str) -> str: ...
    def probe_health(self) -> bool: ...
    async def generate_tokens(
        self, *, prompt: str, session_id: str | None, message_id: str
    ) -> AsyncGenerator[str]: ...
    @property
    def model_loaded(self) -> bool: ...
    async def shutdown(self) -> None: ...
