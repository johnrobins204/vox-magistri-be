"""Composed SQLite repository facade and production factory."""

from typing import Any

from app.repos.characters import SqliteCharacterRepo
from app.repos.db import SqliteDatabase
from app.repos.messages import SqliteMessageRepo
from app.repos.repo_helpers import sqlite_path
from app.repos.sessions import MUTATION_UNSET as SESSION_MUTATION_UNSET
from app.repos.sessions import SqliteSessionRepo
from app.repos.turns import MUTATION_UNSET as TURN_MUTATION_UNSET
from app.repos.turns import SqliteTurnRepo
from app.repos.world import SqliteWorldRepo
from app.schemas.turn import TurnDraft, TurnDraftValidation


class SqliteSessionStore:
    """Delegate the session and world store protocols over one database."""

    def __init__(self, path: str) -> None:
        self._db = SqliteDatabase(path)
        self._sessions = SqliteSessionRepo(self._db)
        self._messages = SqliteMessageRepo(self._db)
        self._characters = SqliteCharacterRepo(self._db)
        self._turns = SqliteTurnRepo(self._db)
        self._world = SqliteWorldRepo(self._db)
        self._closed = False

    def get_session(self, session_id: str) -> list[dict[str, Any]] | None:
        return self._sessions.get_session(session_id)

    def create_session(
        self,
        session_id: str,
        character: dict[str, object] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        return self._sessions.create_session(session_id, character, campaign_setup)

    def get_campaign_setup(self, session_id: str) -> dict[str, Any] | None:
        return self._sessions.get_campaign_setup(session_id)

    def get_encounter(self, session_id: str) -> dict[str, Any] | None:
        return self._sessions.get_encounter(session_id)

    def save_encounter(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        return self._sessions.save_encounter(session_id, encounter)

    def get_character(self, session_id: str) -> dict[str, Any] | None:
        return self._sessions.get_character(session_id)

    def get_character_by_id(self, character_id: str) -> dict[str, Any]:
        return self._characters.get_character_by_id(character_id)

    def list_characters(self) -> list[dict[str, Any]]:
        return self._characters.list_characters()

    def create_character(self, character: dict[str, object]) -> dict[str, Any]:
        return self._characters.create_character(character)

    def update_character(
        self,
        character_id: str,
        character: dict[str, object],
    ) -> dict[str, Any]:
        return self._characters.update_character(character_id, character)

    def delete_character(self, character_id: str) -> None:
        return self._characters.delete_character(character_id)

    def get_turn_draft(
        self,
        session_id: str,
        draft_id: str | None = None,
    ) -> dict[str, Any] | None:
        return self._turns.get_turn_draft(session_id, draft_id)

    def start_turn_draft(
        self,
        session_id: str,
        draft: dict[str, Any] | TurnDraft | None = None,
        *,
        prompt: str = "",
        plan: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._turns.start_turn_draft(
            session_id,
            draft,
            prompt=prompt,
            plan=plan,
        )

    def update_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        prompt: str | None = None,
        plan: dict[str, Any] | None = None,
        validation: dict[str, Any] | TurnDraftValidation | None = None,
    ) -> dict[str, Any]:
        return self._turns.update_turn_draft(
            session_id,
            draft_id,
            revision,
            prompt=prompt,
            plan=plan,
            validation=validation,
        )

    def cancel_turn_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> dict[str, Any]:
        return self._turns.cancel_turn_draft(session_id, draft_id, revision)

    def get_committed_turn(
        self,
        session_id: str,
        turn_identity: str,
    ) -> dict[str, Any] | None:
        return self._turns.get_committed_turn(session_id, turn_identity)

    def list_committed_turns(self, session_id: str) -> list[dict[str, Any]]:
        return self._turns.list_committed_turns(session_id)

    def save_committed_turn_display(
        self,
        session_id: str,
        turn_identity: str,
        *,
        status: str,
        narration: str | None = None,
        display_error: str | None = None,
        retryable: bool = False,
        declaration_message_id: str | None = None,
        reply_message_id: str | None = None,
    ) -> dict[str, Any]:
        return self._turns.save_committed_turn_display(
            session_id,
            turn_identity,
            status=status,
            narration=narration,
            display_error=display_error,
            retryable=retryable,
            declaration_message_id=declaration_message_id,
            reply_message_id=reply_message_id,
        )

    def get_committed_turn_display(
        self,
        session_id: str,
        turn_identity: str,
    ) -> dict[str, Any] | None:
        return self._turns.get_committed_turn_display(session_id, turn_identity)

    def commit_turn(
        self,
        session_id: str,
        *,
        draft_id: str | None = None,
        revision: int | None = None,
        identity: str | dict[str, Any] | None = None,
        commit_identity: str | dict[str, Any] | None = None,
        turn: dict[str, Any] | None = None,
        prepared_turn: dict[str, Any] | None = None,
        immutable_turn: dict[str, Any] | None = None,
        character: dict[str, object] | None | object = TURN_MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = TURN_MUTATION_UNSET,
        economy: dict[str, Any] | None | object = TURN_MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
        final_intent: dict[str, Any] | None = None,
        receipt: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._turns.commit_turn(
            session_id,
            draft_id=draft_id,
            revision=revision,
            identity=identity,
            commit_identity=commit_identity,
            turn=turn,
            prepared_turn=prepared_turn,
            immutable_turn=immutable_turn,
            character=character,
            encounter=encounter,
            economy=economy,
            audit=audit,
            final_intent=final_intent,
            receipt=receipt,
        )

    def commit_mutation(
        self,
        session_id: str,
        *,
        character: dict[str, object] | None | object = SESSION_MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = SESSION_MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._sessions.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def save_mutation_result(
        self,
        session_id: str,
        *,
        character: dict[str, object] | None | object = SESSION_MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = SESSION_MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self._sessions.save_mutation_result(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def list_mutation_audit(
        self,
        session_id: str,
        limit: int = 100,
    ) -> list[dict[str, Any]]:
        return self._sessions.list_mutation_audit(session_id, limit)

    def create_message(
        self,
        session_id: str,
        message_id: str,
        payload: dict[str, Any],
        status: str = "queued",
    ) -> dict[str, Any]:
        return self._messages.create_message(session_id, message_id, payload, status)

    def commit_inference_reply(
        self,
        session_id: str,
        user_message_id: str,
        content: str,
        *,
        meta: dict[str, object] | None = None,
        reply_id: str | None = None,
    ) -> dict[str, Any]:
        return self._messages.commit_inference_reply(
            session_id,
            user_message_id,
            content,
            meta=meta,
            reply_id=reply_id,
        )

    def get_message(self, session_id: str, message_id: str) -> dict[str, Any] | None:
        return self._messages.get_message(session_id, message_id)

    def get_by_client_id(
        self,
        session_id: str,
        client_message_id: str,
    ) -> dict[str, Any] | None:
        return self._messages.get_by_client_id(session_id, client_message_id)

    def list_messages(self, session_id: str) -> list[dict[str, Any]]:
        return self._messages.list_messages(session_id)

    def update_message_status(
        self,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict[str, Any] | None = None,
    ) -> None:
        return self._messages.update_message_status(session_id, message_id, status, meta)

    def update_message(
        self,
        session_id: str,
        message_id: str,
        *,
        content: str | None = None,
        canon: bool | None = None,
        meta: dict[str, Any] | None = None,
        reason: str = "edit",
    ) -> dict[str, Any]:
        return self._messages.update_message(
            session_id,
            message_id,
            content=content,
            canon=canon,
            meta=meta,
            reason=reason,
        )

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
    ) -> dict[str, Any]:
        return self._world.create_entity(
            name=name,
            kind=kind,
            aliases=aliases,
            notes=notes,
            status=status,
            session_id=session_id,
            evidence=evidence,
        )

    def get_entity(self, entity_id: str) -> dict[str, Any]:
        return self._world.get_entity(entity_id)

    def list_entities(
        self,
        session_id: str | None = None,
        *,
        status: str | None = None,
        kind: str | None = None,
    ) -> list[dict[str, Any]]:
        return self._world.list_entities(session_id, status=status, kind=kind)

    def update_entity(
        self,
        entity_id: str,
        changes: dict[str, Any],
    ) -> dict[str, Any]:
        return self._world.update_entity(entity_id, changes)

    def delete_entity(self, entity_id: str) -> None:
        return self._world.delete_entity(entity_id)

    def create_note(
        self,
        *,
        session_id: str,
        title: str,
        content: str = "",
    ) -> dict[str, Any]:
        return self._world.create_note(
            session_id=session_id,
            title=title,
            content=content,
        )

    def get_note(self, note_id: str) -> dict[str, Any]:
        return self._world.get_note(note_id)

    def list_notes(self, session_id: str) -> list[dict[str, Any]]:
        return self._world.list_notes(session_id)

    def update_note(
        self,
        note_id: str,
        changes: dict[str, Any],
    ) -> dict[str, Any]:
        return self._world.update_note(note_id, changes)

    def delete_note(self, note_id: str) -> None:
        return self._world.delete_note(note_id)

    def close(self) -> None:
        if self._closed:
            return
        self._db.close()
        self._closed = True


def make_default_repos(database_url: str = "sqlite:///:memory:") -> dict[str, Any]:
    store = SqliteSessionStore(sqlite_path(database_url))
    return {"session": store, "world": store}


def seed_sample_data(repos: dict[str, Any]) -> None:
    store = repos["session"]
    if store.get_session("demo") is not None:
        return
    store.create_session("demo")
    store.create_message(
        "demo",
        "msg-1",
        {"client_message_id": None, "role": "user", "content": "Hello world!", "meta": {}},
    )
