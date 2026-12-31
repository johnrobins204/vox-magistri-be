"""Read-only, contextual conversation for an unfinished player turn."""

from __future__ import annotations

import sqlite3
from typing import Any
from uuid import NAMESPACE_URL, uuid5

from app.intelligence.prompts import build_turn_interview_messages
from app.intelligence.voice_configs.voice_config import get_voice_params
from app.intelligence.voice_configs.voice_types import VoicePreset
from app.intelligence.workflows import WorkflowSubmission
from app.models.encounter import EncounterState
from app.schemas.turn import TurnDraft
from app.type_defs import InferenceRole


class TurnInterviewError(ValueError):
    """A turn interview request cannot be processed."""


class TurnInterviewService:
    def __init__(self, store: Any, inference: Any) -> None:
        if store is None:
            raise ValueError("interview store is required")
        if inference is None:
            raise ValueError("interview inference service is required")
        self.store = store
        self.inference = inference

    @staticmethod
    def _message_id(
        session_id: str,
        draft_id: str,
        request_id: str,
    ) -> str:
        return str(
            uuid5(
                NAMESPACE_URL,
                f"vox-magistri:turn-interview:{session_id}:{draft_id}:{request_id}",
            )
        )

    def _load_draft(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> TurnDraft:
        try:
            raw = self.store.get_turn_draft(session_id, draft_id)
        except KeyError as exc:
            raise TurnInterviewError("draft_not_found") from exc

        if raw is None:
            raise TurnInterviewError("draft_not_found")

        draft = TurnDraft.model_validate(raw)

        if draft.draft_id != draft_id:
            raise TurnInterviewError("draft_not_found")

        if draft.lifecycle != "active":
            raise TurnInterviewError("draft_not_active")

        if draft.revision != revision:
            raise TurnInterviewError("stale_revision")

        return draft

    def _history(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        *,
        exclude_message_id: str | None = None,
    ) -> list[dict[str, str]]:
        selected = []

        for row in self.store.list_messages(session_id):
            meta = row.get("meta") or {}

            if meta.get("draft_id") != draft_id:
                continue
            if meta.get("draft_revision") != revision:
                continue
            if meta.get("turn_interview") not in {"question", "reply"}:
                continue
            if row.get("id") == exclude_message_id:
                continue
            if row.get("status") != "completed":
                continue
            if row.get("role") not in {"user", "assistant"}:
                continue

            content = row.get("content")
            if not isinstance(content, str):
                continue

            selected.append({
                "role": row["role"],
                "content": content,
            })

        return selected[-6:]

    def _economy_context(
        self,
        encounter: EncounterState | None,
        actor_id: str | None,
    ) -> dict[str, int]:
        if encounter is None or not actor_id:
            return {}

        state = encounter.actor_economies.get(actor_id)
        if state is None:
            return {}

        return {
            "walk_remaining": state.movement.walk_remaining,
            "action_remaining": state.finite.action_remaining,
            "bonus_remaining": state.finite.bonus_remaining,
            "reaction_remaining": state.finite.reaction_remaining,
        }

    def history(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
    ) -> list[dict[str, str]]:
        self._load_draft(session_id, draft_id, revision)
        return self._history(session_id, draft_id, revision)

    def interview(
        self,
        session_id: str,
        draft_id: str,
        revision: int,
        request_id: str,
        question: str,
    ) -> dict[str, Any]:
        draft = self._load_draft(session_id, draft_id, revision)

        if not isinstance(request_id, str) or not 1 <= len(request_id) <= 128:
            raise TurnInterviewError("invalid request_id")

        if not isinstance(question, str) or not question.strip():
            raise TurnInterviewError("interview question must not be empty")

        if len(question) > 1000:
            raise TurnInterviewError("interview question exceeds 1000 characters")

        question = question.strip()
        message_id = self._message_id(session_id, draft_id, request_id)

        existing = self.store.get_message(session_id, message_id)

        if existing is not None:
            if existing.get("content") != question:
                raise TurnInterviewError("request_id reused with different question")

            if existing.get("status") == "completed":
                reply = self._find_reply(session_id, message_id)
                if reply is not None:
                    return self._result(
                        draft_id,
                        revision,
                        message_id,
                        reply,
                    )

            # A failed request requires an explicit new request ID.
            if existing.get("status") == "error":
                raise TurnInterviewError("interview_failed_use_new_request_id")

            raise TurnInterviewError("interview_in_progress")

        raw_encounter = self.store.get_encounter(session_id)
        encounter = (
            EncounterState.model_validate(raw_encounter)
            if raw_encounter is not None
            else None
        )

        raw_character = self.store.get_character(session_id)

        plan = draft.plan.model_dump(mode="json")
        actor_id = plan.get("actor_id")

        history = self._history(
            session_id,
            draft_id,
            revision,
            exclude_message_id=message_id,
        )

        voice = get_voice_params(VoicePreset.TURN_INTERVIEWER)

        messages = build_turn_interview_messages(
            voice=voice,
            question=question,
            draft=draft.model_dump(mode="json"),
            history=history,
            character=raw_character,
            encounter=(
                encounter.model_dump(mode="json")
                if encounter is not None
                else None
            ),
            economy=self._economy_context(encounter, actor_id),
        )

        metadata = {
            "kind": "admin",
            "draft_id": draft_id,
            "draft_revision": revision,
            "turn_interview": "question",
            "request_id": request_id,
            "authoritative": False,
        }

        # Database uniqueness on (session_id, id) prevents duplicate inserts.
        try:
            self.store.create_message(
                session_id,
                message_id,
                {
                    "role": "user",
                    "content": question,
                    "meta": metadata,
                },
                status="queued",
            )
        except sqlite3.IntegrityError as exc:
            raise TurnInterviewError("interview_in_progress") from exc

        try:
            output = self.inference.submit_workflow(
                WorkflowSubmission(
                    workflow="plain_chat",
                    input={"messages": messages},
                ),
                message_id=message_id,
                role=InferenceRole.NARRATION,
            )

            text = getattr(output, "text", None)
            if not isinstance(text, str) or not text.strip():
                raise TurnInterviewError("interviewer returned an empty response")

            reply = self.store.commit_inference_reply(
                session_id,
                message_id,
                text.strip(),
                meta={
                    "kind": "admin",
                    "draft_id": draft_id,
                    "draft_revision": revision,
                    "turn_interview": "reply",
                    "authoritative": False,
                },
            )

            return self._result(
                draft_id,
                revision,
                message_id,
                reply,
            )

        except Exception:
            self.store.update_message_status(
                session_id,
                message_id,
                "error",
                meta={"interview_error": True},
            )
            raise

    def _find_reply(
        self,
        session_id: str,
        message_id: str,
    ) -> dict[str, Any] | None:
        for row in self.store.list_messages(session_id):
            meta = row.get("meta") or {}
            if (
                row.get("role") == "assistant"
                and meta.get("reply_to") == message_id
                and meta.get("turn_interview") == "reply"
            ):
                return row
        return None

    @staticmethod
    def _result(
        draft_id: str,
        revision: int,
        message_id: str,
        reply: dict[str, Any],
    ) -> dict[str, Any]:
        return {
            "draft_id": draft_id,
            "revision": revision,
            "message_id": message_id,
            "reply_id": reply["id"],
            "reply": reply["content"],
            "authoritative": False,
        }


__all__ = ["TurnInterviewError", "TurnInterviewService"]
